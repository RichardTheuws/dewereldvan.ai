"""Proxy-headers alleen van de eigen proxies, en geen token in Referer of meetstap (0.129.1).

Code-review 0.128–0.129: op het gedeelde webnet kon elke container ``CF-Connecting-IP`` en
``X-Forwarded-*`` meesturen (bevinding 4), en een inloglink of groepsuitnodiging lekte via Referer
naar de Caddy-log die Visitr kopieert (bevinding 2).
"""

from __future__ import annotations

import asyncio
from concurrent.futures import ThreadPoolExecutor

import pytest
from app.proxy_trust import TrustedProxyMiddleware
from fastapi.testclient import TestClient


def _arun(coro):
    # Eigen thread met eigen loop: na de e2e-suite (Playwright) draait er al een loop.
    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(asyncio.run, coro).result()


def _run(trusted: str, client: tuple[str, int], headers: list[tuple[bytes, bytes]]) -> dict:
    seen: dict = {}

    async def inner(scope, receive, send):
        seen["client"] = scope["client"]
        seen["scheme"] = scope["scheme"]
        seen["headers"] = dict(scope["headers"])

    mw = TrustedProxyMiddleware(inner, trusted)
    scope = {"type": "http", "scheme": "http", "client": client, "headers": headers, "path": "/"}
    _arun(mw(scope, None, None))
    return seen


_SPOOF = [
    (b"cf-connecting-ip", b"203.0.113.7"),
    (b"x-forwarded-for", b"203.0.113.8"),
    (b"x-forwarded-proto", b"https"),
    (b"host", b"dewereldvan.ai"),
]


def test_onbekende_host_krijgt_geen_proxy_headers():
    seen = _run("caddy-bestaat-niet.invalid,172.18.0.2", ("172.18.0.40", 5000), _SPOOF)
    assert seen["client"] == ("172.18.0.40", 5000)
    assert seen["scheme"] == "http"
    assert b"cf-connecting-ip" not in seen["headers"]
    assert b"x-forwarded-for" not in seen["headers"]
    assert seen["headers"][b"host"] == b"dewereldvan.ai"


@pytest.mark.parametrize("trusted", ["172.18.0.2", "172.18.0.0/30", "*", "localhost"])
def test_vertrouwde_proxy_mag_ze_zetten(trusted):
    peer = "127.0.0.1" if trusted == "localhost" else "172.18.0.2"
    seen = _run(trusted, (peer, 5000), _SPOOF)
    assert seen["client"] == ("203.0.113.8", 0)
    assert seen["scheme"] == "https"
    assert seen["headers"][b"cf-connecting-ip"] == b"203.0.113.7"


def test_zonder_proxy_headers_geen_dns(monkeypatch):
    mw = TrustedProxyMiddleware(lambda *a: None, "caddy")

    async def boom():
        raise AssertionError("geen opzoeking nodig zonder proxy-headers")

    monkeypatch.setattr(mw, "_resolve", boom)

    async def inner(scope, receive, send):
        return None

    mw.app = inner
    scope = {"type": "http", "client": ("1.2.3.4", 1), "headers": [(b"host", b"x")]}
    _arun(mw(scope, None, None))


def test_nieuw_adres_van_caddy_wordt_meteen_opgezocht(monkeypatch):
    # Caddy herstart met een nieuw adres: de cache houdt het oude adres geen minuut vast.
    adressen = iter([{"172.18.0.2"}, {"172.18.0.9"}])
    mw = TrustedProxyMiddleware(lambda *a: None, "caddy")

    async def resolve():
        import time

        mw._resolved = frozenset(next(adressen))
        mw._resolved_at = time.monotonic() - 10

    monkeypatch.setattr(mw, "_resolve", resolve)
    assert _arun(mw._is_trusted("172.18.0.2"))
    assert _arun(mw._is_trusted("172.18.0.9"))


def test_standaard_alleen_caddy_en_eigen_cloudflared():
    from app.config import Settings

    assert Settings(secret_key="x").trusted_proxies == "caddy,cloudflared"


# --- Tokenpagina's: geen Referer, geen meetstap ------------------------------------------
@pytest.fixture
def client(engine, fake_email):
    from app.db import get_db
    from app.deps import email_sender as email_sender_dep
    from app.main import app
    from sqlalchemy.orm import sessionmaker

    SessionTest = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)

    def _override_get_db():
        db = SessionTest()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = _override_get_db
    app.dependency_overrides[email_sender_dep] = lambda: fake_email
    try:
        yield TestClient(app, base_url="https://testserver")
    finally:
        app.dependency_overrides.clear()


@pytest.mark.parametrize("pad", ["/auth/verify?token=bestaat-niet", "/uitnodiging/bestaat-niet"])
def test_tokenpagina_stuurt_geen_referer_en_geen_stap(client, pad):
    resp = client.get(pad)
    assert resp.status_code in (400, 410)
    assert resp.headers["referrer-policy"] == "no-referrer"
    assert '<meta name="referrer" content="no-referrer">' in resp.text
    assert "/api/stap" not in resp.text


def test_template_tokenpaden():
    from types import SimpleNamespace

    from app.main import app

    tpl = app.state.templates.env.get_template("_seo_head.html")

    def render(pad):
        req = SimpleNamespace(url=SimpleNamespace(path=pad))
        return tpl.render(request=req, seo_title="t", noindex=True)

    for pad in ("/auth/verify", "/uitnodiging/abc"):
        assert "/api/stap" not in render(pad)
        assert 'content="no-referrer"' in render(pad)
    assert "/api/stap" in render("/gids")
    assert 'content="no-referrer"' not in render("/gids")
