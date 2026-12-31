"""Telpunt voor Visitr: GET /api/metrics/aanvragen (alleen aantallen)."""

from __future__ import annotations

from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

GEHEIM = "proefgeheim-voor-de-test"
URL = "/api/metrics/aanvragen?van=2026-12-01&tot=2026-12-31"
MIDDEN = datetime(2026, 12, 10, 12, 0)


@pytest.fixture
def client(db, monkeypatch):
    from app.config import settings
    from app.db import get_db
    from app.main import app

    monkeypatch.setattr(settings, "metrics_secret", GEHEIM)
    app.dependency_overrides[get_db] = lambda: db
    try:
        yield TestClient(app, base_url="https://testserver")
    finally:
        app.dependency_overrides.clear()


def _haal(client, url=URL, geheim=GEHEIM):
    koppen = {} if geheim is None else {"x-metrics-secret": geheim}
    return client.get(url, headers=koppen)


@pytest.fixture
def lid(db, make_member):
    def _maak(email, *, op=MIDDEN, uitgenodigd_op=None, **kw):
        from app.models import AuditAction, AuditLog

        member = make_member(email=email, name="Naam Achternaam", **kw)
        member.created_at = op
        if uitgenodigd_op is not None:
            db.add(AuditLog(
                action=AuditAction.invite_registration,
                target_member_id=member.id,
                created_at=uitgenodigd_op,
            ))
        db.flush()
        return member

    return _maak


def test_nul_is_200_met_leeg_antwoord(client):
    resp = _haal(client)
    assert resp.status_code == 200
    assert resp.content == b""
    assert resp.headers["content-type"].startswith("text/plain")
    assert "set-cookie" not in resp.headers


@pytest.mark.parametrize("geheim", [None, "", "fout", GEHEIM + "x", GEHEIM[:-1]])
def test_zonder_juist_geheim_401(client, lid, geheim):
    lid("echt@bedrijf.nl")
    resp = _haal(client, geheim=geheim)
    assert resp.status_code == 401
    assert "dewereldvan" not in resp.text
    assert "set-cookie" not in resp.headers


def test_niet_ascii_geheim_is_401_geen_500(client):
    resp = client.get(URL, headers={"x-metrics-secret": "é".encode("latin-1")})
    assert resp.status_code == 401


@pytest.mark.parametrize("ingesteld", ["", "   "])
def test_leeg_ingesteld_geheim_laat_niemand_toe(client, monkeypatch, ingesteld):
    from app.config import settings

    monkeypatch.setattr(settings, "metrics_secret", ingesteld)
    for geheim in (None, "", ingesteld):
        assert _haal(client, geheim=geheim).status_code == 401


def test_database_weg_503(client):
    from app.db import get_db
    from app.main import app

    kapot = create_engine("sqlite:////bestaat-niet/nergens.db")
    app.dependency_overrides[get_db] = lambda: Session(kapot)
    resp = _haal(client)
    assert resp.status_code == 503
    assert "dewereldvan" not in resp.text
    # Zonder geheim blijft het 401, ook als de database weg is.
    assert _haal(client, geheim=None).status_code == 401


def test_telt_per_bron_en_geeft_geen_persoonsgegevens(client, lid):
    lid("een@bedrijf.nl")
    lid("twee@bedrijf.nl", uitgenodigd_op=MIDDEN)
    lid("drie@bedrijf.nl", uitgenodigd_op=MIDDEN)
    # Bestaand lid dat later de link gebruikt: bron blijft onbekend.
    lid("vier@bedrijf.nl", uitgenodigd_op=MIDDEN + timedelta(days=3))
    resp = _haal(client)
    assert resp.status_code == 200
    assert resp.text == (
        "dewereldvan.ai\tuitnodiging\t2\n"
        "dewereldvan.ai\t__totaal__\t4\n"
    )


def test_wachtrij_spam_geschorst_admin_en_testadressen_tellen_niet(client, lid):
    from app.models import MemberRole, MemberStatus

    lid("wacht@bedrijf.nl", status=MemberStatus.pending)
    lid("spam@bedrijf.nl", status=MemberStatus.rejected)
    lid("weg@bedrijf.nl", status=MemberStatus.suspended)
    lid("baas@bedrijf.nl", role=MemberRole.admin)
    lid("admin@dewereldvan.ai")  # staat in ADMIN_EMAILS
    lid("a@example.com")
    lid("b@sub.example.org")
    lid("c@iets.test")
    lid("d+test@bedrijf.nl")
    resp = _haal(client)
    assert resp.status_code == 200
    assert resp.content == b""


def test_grenzen_zijn_nederlandse_dagen_inclusief(client, lid):
    # December is UTC+1: 1 december begint om 30-11 23:00 UTC.
    lid("vroeg@bedrijf.nl", op=datetime(2026, 11, 30, 22, 59))
    lid("eerste@bedrijf.nl", op=datetime(2026, 11, 30, 23, 0))
    lid("laatste@bedrijf.nl", op=datetime(2026, 12, 31, 22, 59))
    lid("laat@bedrijf.nl", op=datetime(2026, 12, 31, 23, 0))
    assert _haal(client).text == "dewereldvan.ai\t__totaal__\t2\n"


@pytest.mark.parametrize("query", [
    "",
    "?van=2026-12-01",
    "?van=gisteren&tot=2026-12-31",
    "?van=2026-12-31&tot=2026-12-01",
    "?van=9999-12-31&tot=9999-12-31",
])
def test_onbruikbare_periode_400(client, query):
    assert _haal(client, url="/api/metrics/aanvragen" + query).status_code == 400


def test_echte_uitnodiging_en_formulier(client, db, make_member):
    """Via de echte routes: de bron volgt uit wat die routes zelf wegschrijven."""
    from app.services import group_invite

    beheerder = make_member(email="baas@bedrijf.nl")
    token = group_invite.generate(db, beheerder).token
    beheerder.created_at = datetime(2020, 1, 1)
    db.commit()

    pagina = client.get(f"/uitnodiging/{token}").text
    csrf = pagina.split('name="csrf_token" value="')[1].split('"')[0]
    resp = client.post(
        f"/uitnodiging/{token}",
        data={"name": "Nieuw Lid", "email": "nieuw@bedrijf.nl", "csrf_token": csrf},
        follow_redirects=False,
    )
    assert resp.status_code == 303

    vandaag = datetime.now().date()
    url = (
        f"/api/metrics/aanvragen?van={vandaag - timedelta(days=2)}"
        f"&tot={vandaag + timedelta(days=2)}"
    )
    assert _haal(client, url=url).text == (
        "dewereldvan.ai\tuitnodiging\t1\n"
        "dewereldvan.ai\t__totaal__\t1\n"
    )
