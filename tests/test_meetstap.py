"""Meetpunt voor Visitr: POST /api/stap?s=geladen (0.129.0, dev-actie meetdekking 18-12-2026).

Contract gelijk aan Stuurby en visitr.theuws.com: bekende stap 204, anders 400; buiten CSRF
(sendBeacon stuurt geen eigen headers); niets opgeslagen. Het script staat in elke pagina met
``_seo_head.html``, behalve onder /admin.
"""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient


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


@pytest.mark.parametrize("pad", [
    "/api/stap?s=geladen&c=&b=",
    "/api/stap?s=geladen&c=nieuwsbrief&b=linkedin",
    "/api/stap?s=geladen",
])
def test_geladen_204_zonder_csrf_en_zonder_sessie(client, pad):
    # Geen cookie, geen CSRF-header: precies wat navigator.sendBeacon stuurt.
    resp = client.post(pad)
    assert resp.status_code == 204
    assert resp.content == b""
    assert "set-cookie" not in {k.lower() for k in resp.headers}


@pytest.mark.parametrize("pad", ["/api/stap", "/api/stap?s=verzonnen", "/api/stap?s=geladen2",
                                 "/api/stap?s=geladen&s=geladen", "/api/stap?s="])
def test_onbekende_stap_400(client, pad):
    assert client.post(pad).status_code == 400


def test_alleen_post(client):
    assert client.get("/api/stap?s=geladen").status_code == 405


def test_csrf_blijft_gelden_voor_andere_paden(client):
    # De uitzondering is precies /api/stap, geen prefix: elders blijft een POST zonder token
    # geweigerd.
    assert client.post("/api/stappen?s=geladen").status_code in (403, 404)
    assert client.post("/register", data={"email": "x@example.com"}).status_code == 403


@pytest.mark.parametrize("pad", ["/", "/gek-genoeg", "/gids"])
def test_publieke_pagina_stuurt_de_stap(client, pad):
    html = client.get(pad).text
    assert '"/api/stap?s=geladen&c="' in html
    assert "navigator.sendBeacon" in html


def test_niet_onder_admin():
    from types import SimpleNamespace

    from app.main import app

    tpl = app.state.templates.env.get_template("_seo_head.html")

    def render(pad):
        req = SimpleNamespace(url=SimpleNamespace(path=pad))
        return tpl.render(request=req, seo_title="t", noindex=True)

    assert "/api/stap" not in render("/admin/queue")
    assert "/api/stap" in render("/leden/iemand")
