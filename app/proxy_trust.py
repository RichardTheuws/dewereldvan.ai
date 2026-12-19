"""Proxy-headers alleen vertrouwen van de eigen proxies (0.129.1).

Sinds 0.128.0 hangt de app aan het gedeelde ``webnet`` van theuws-prod, waar elke container
``dewereldvan-web:8000`` rechtstreeks kan bereiken. ``ProxyHeadersMiddleware(trusted_hosts="*")``
nam dan van iedereen ``X-Forwarded-For`` en ``X-Forwarded-Proto`` aan, en ``security.client_ip``
las ``CF-Connecting-IP`` blind: een container op webnet kon zo elk bezoekers-IP opgeven en de
per-IP-limieten omzeilen (o.a. de bezoeker-AI-cap).

Deze middleware vertrouwt die headers alleen als de verbinding komt van een host in
``TRUSTED_PROXIES``: namen (Docker-DNS, standaard ``caddy`` en de eigen ``cloudflared``),
IP-adressen of CIDR's, komma-gescheiden; ``*`` = alles. Van elke andere host worden
``CF-Connecting-IP`` en de ``X-Forwarded-*``-headers weggehaald voordat de app ze ziet, en is
``request.client.host`` het echte adres van die host.

Een naam wordt opgezocht als een request proxy-headers draagt en de cache ouder is dan ``_TTL``
seconden, of meteen (hooguit één keer per ``_RETRY`` seconden) als een onbekende host ze stuurt:
zo kost een herstart van Caddy met een nieuw adres geen minuut aan verkeerde IP's.
"""

from __future__ import annotations

import asyncio
import ipaddress
import logging
import socket
import time

from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware

log = logging.getLogger(__name__)

_PROXY_HEADERS = frozenset(
    {
        b"cf-connecting-ip",
        b"x-forwarded-for",
        b"x-forwarded-proto",
        b"x-forwarded-host",
        b"forwarded",
    }
)
_TTL = 60.0
_RETRY = 5.0


class TrustedProxyMiddleware:
    def __init__(self, app, trusted: str) -> None:
        self.app = app
        self._forwarded = ProxyHeadersMiddleware(app, trusted_hosts="*")
        self._all = False
        self._nets: list[ipaddress.IPv4Network | ipaddress.IPv6Network] = []
        self._names: list[str] = []
        for item in (part.strip() for part in trusted.split(",")):
            if not item:
                continue
            if item == "*":
                self._all = True
                continue
            try:
                self._nets.append(ipaddress.ip_network(item, strict=False))
            except ValueError:
                self._names.append(item)
        self._resolved: frozenset[str] = frozenset()
        self._resolved_at = float("-inf")

    async def _resolve(self) -> None:
        loop = asyncio.get_running_loop()
        found: set[str] = set()
        for name in self._names:
            try:
                infos = await loop.getaddrinfo(name, None, type=socket.SOCK_STREAM)
            except OSError:
                continue
            found.update(info[4][0] for info in infos)
        self._resolved = frozenset(found)
        self._resolved_at = time.monotonic()

    def _in_nets(self, host: str) -> bool:
        try:
            ip = ipaddress.ip_address(host)
        except ValueError:
            return False
        return any(ip in net for net in self._nets)

    async def _is_trusted(self, host: str | None) -> bool:
        if self._all:
            return True
        if not host:
            return False
        if self._in_nets(host):
            return True
        if not self._names:
            return False
        age = time.monotonic() - self._resolved_at
        if age > _TTL or (host not in self._resolved and age > _RETRY):
            await self._resolve()
        return host in self._resolved

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] not in ("http", "websocket"):
            return await self.app(scope, receive, send)
        headers = scope.get("headers") or []
        if not any(name in _PROXY_HEADERS for name, _ in headers):
            return await self.app(scope, receive, send)
        client = scope.get("client")
        host = client[0] if client else None
        if await self._is_trusted(host):
            return await self._forwarded(scope, receive, send)
        log.warning("proxy-headers genegeerd van niet-vertrouwde host %s", host)
        scope = dict(scope)
        scope["headers"] = [(n, v) for n, v in headers if n not in _PROXY_HEADERS]
        return await self.app(scope, receive, send)
