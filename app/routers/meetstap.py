"""POST /api/stap?s=geladen: de stap "geladen" voor Visitr (0.129.0, meetdekking 18-12-2026).

Het verzoek zelf is de meting: Visitr leest de Caddy-toegangslog van theuws-prod en telt een
landing pas als bevestigd mens als er een POST op ``/api/stap?s=geladen`` bij hoort (Visitr
``log/classificeer.py``, ``_is_js_verzoek``). Zelfde contract als Stuurby en visitr.theuws.com:
bekende stap 204, anders 400.

Er wordt niets opgeslagen of gelogd en er is geen rate limit: het endpoint doet niets, en een
limiet per adres zou bezoekers achter één adres (kantoor, school) wegfilteren. De browser stuurt
met ``navigator.sendBeacon`` (zonder eigen headers), daarom staat dit pad buiten de
CSRF-controle (``app/csrf.py``). Vervalsen levert niets op.
"""

from __future__ import annotations

from fastapi import APIRouter, Request, Response

router = APIRouter()

PAD = "/api/stap"
STAPPEN = frozenset({"geladen"})


@router.post(PAD, include_in_schema=False)
async def stap(request: Request) -> Response:
    waarden = request.query_params.getlist("s")
    bekend = len(waarden) == 1 and waarden[0] in STAPPEN
    return Response(status_code=204 if bekend else 400)
