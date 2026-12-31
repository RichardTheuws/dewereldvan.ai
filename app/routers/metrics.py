"""GET /api/metrics/aanvragen: het telpunt voor Visitr (nieuwe aanmeldingen per bron).

Antwoord in tekst, per regel ``domein<TAB>bron<TAB>aantal`` plus
``domein<TAB>__totaal__<TAB>aantal``. Niets te tellen is 200 met een leeg antwoord, geen
toegang 401, database niet te lezen 503. Alleen-lezen, alleen aantallen. Betalingen kent
dit platform niet, dus die staan er niet in.
"""

from __future__ import annotations

import hmac
import logging
from datetime import date, timedelta

from fastapi import APIRouter, Depends, Request
from fastapi.responses import PlainTextResponse
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.config import settings
from app.db import get_db
from app.services import metrics_service

router = APIRouter()
logger = logging.getLogger(__name__)

PAD = "/api/metrics/aanvragen"
DOMEIN = "dewereldvan.ai"
_KOPPEN = {"Cache-Control": "no-store"}


def _antwoord(tekst: str, status: int = 200) -> PlainTextResponse:
    return PlainTextResponse(tekst, status_code=status, headers=_KOPPEN)


def _toegang(request: Request) -> bool:
    geheim = settings.metrics_secret.strip()
    if not geheim:
        return False
    gegeven = request.headers.get("x-metrics-secret", "")
    # Bytes: compare_digest weigert niet-ASCII strings met een TypeError.
    return hmac.compare_digest(gegeven.encode("utf-8"), geheim.encode("utf-8"))


@router.get(PAD, include_in_schema=False)
def aanvragen(
    request: Request,
    van: str = "",
    tot: str = "",
    db: Session = Depends(get_db),
) -> PlainTextResponse:
    if not _toegang(request):
        return _antwoord("geen toegang\n", 401)
    try:
        eerste, laatste = date.fromisoformat(van), date.fromisoformat(tot)
        dag_na_laatste = laatste + timedelta(days=1)
        if laatste < eerste:
            raise ValueError
    except (ValueError, OverflowError):
        return _antwoord("van en tot als JJJJ-MM-DD, van niet na tot\n", 400)

    try:
        totaal, per_bron = metrics_service.aanmeldingen(db, eerste, dag_na_laatste)
    except SQLAlchemyError as fout:
        # Alleen het type: de melding zelf kan verbindingsgegevens bevatten.
        logger.error("telpunt: database niet te lezen (%s)", type(fout).__name__)
        return _antwoord("niet te lezen\n", 503)

    if not totaal:
        return _antwoord("")
    regels = [f"{DOMEIN}\t{bron}\t{aantal}" for bron, aantal in sorted(per_bron.items())]
    regels.append(f"{DOMEIN}\t__totaal__\t{totaal}")
    return _antwoord("\n".join(regels) + "\n")
