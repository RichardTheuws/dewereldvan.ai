"""Tellingen voor het telpunt van Visitr (``routers/metrics.py``). Alleen-lezen.

Een aanmelding telt als het lid nu ``approved`` is, op de dag van aanmelden
(Nederlandse tijd). Niet mee: de wachtrij (nog niet van spam te onderscheiden),
afgewezen (spam), geschorst, admins en testadressen. Wie zich later wist, verdwijnt
ook uit de telling.

Bron: alleen wat de database al weet. Een lid dat via de groeps-uitnodiging is
aangemaakt heeft bron ``uitnodiging``; van de rest is de bron niet bekend en die
zit alleen in het totaal.
"""

from __future__ import annotations

from collections import Counter
from datetime import UTC, date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.config import settings
from app.models import AuditAction, AuditLog, Member, MemberRole, MemberStatus

TIJDZONE = ZoneInfo("Europe/Amsterdam")
BRON_UITNODIGING = "uitnodiging"

# Gereserveerde namen (RFC 2606/6761): hier zit nooit een echt mens achter.
_TEST_DOMEINEN = ("example.com", "example.net", "example.org")
_TEST_EINDES = (".example", ".test", ".invalid", ".localhost")

# De audit-rij van een nieuw lid via de uitnodiging ontstaat in dezelfde transactie.
# Een later gebruik van de link door een bestaand lid verandert de bron niet.
_ZELFDE_AANMELDING = timedelta(minutes=1)


def is_testadres(email: str) -> bool:
    lokaal, _, domein = email.strip().lower().rpartition("@")
    return (
        "+test" in lokaal
        or any(domein == d or domein.endswith("." + d) for d in _TEST_DOMEINEN)
        or domein.endswith(_TEST_EINDES)
    )


def _utc(dag: date) -> datetime:
    """Middernacht in Nederland als naive UTC, zoals ``created_at`` is opgeslagen."""
    lokaal = datetime.combine(dag, time.min, tzinfo=TIJDZONE)
    return lokaal.astimezone(UTC).replace(tzinfo=None)


def aanmeldingen(db: Session, van: date, voor: date) -> tuple[int, dict[str, int]]:
    """(totaal, aantal per bekende bron) voor ``van`` t/m de dag vóór ``voor``."""
    uitnodiging = (
        select(
            AuditLog.target_member_id.label("member_id"),
            func.min(AuditLog.created_at).label("eerste"),
        )
        .where(AuditLog.action == AuditAction.invite_registration)
        .group_by(AuditLog.target_member_id)
        .subquery()
    )
    rijen = db.execute(
        select(Member.email, Member.created_at, uitnodiging.c.eerste)
        .outerjoin(uitnodiging, uitnodiging.c.member_id == Member.id)
        .where(
            Member.status == MemberStatus.approved,
            Member.role != MemberRole.admin,
            Member.created_at >= _utc(van),
            Member.created_at < _utc(voor),
        )
    ).all()

    totaal = 0
    per_bron: Counter[str] = Counter()
    for email, aangemaakt, uitgenodigd in rijen:
        if email in settings.admin_email_set or is_testadres(email):
            continue
        totaal += 1
        if uitgenodigd is not None and uitgenodigd <= aangemaakt + _ZELFDE_AANMELDING:
            per_bron[BRON_UITNODIGING] += 1
    return totaal, dict(per_bron)
