"""De privacyverklaring noemt de partijen die gegevens van leden verwerken."""

import pytest
from app.db import get_db
from app.main import app
from fastapi.testclient import TestClient


@pytest.fixture
def client(db):
    app.dependency_overrides[get_db] = lambda: db
    try:
        yield TestClient(app, base_url="https://testserver")
    finally:
        app.dependency_overrides.clear()


@pytest.mark.parametrize(
    "regel",
    [
        "<strong>Hetzner</strong>: de server waarop de site en de database draaien.",
        "<strong>Telegram</strong>: de beheerders krijgen daar een melding met je naam "
        "en e-mailadres als je je aanmeldt.",
    ],
    ids=["hetzner", "telegram"],
)
def test_privacyverklaring_noemt_partij(client, regel):
    response = client.get("/privacy")
    assert response.status_code == 200
    assert regel in response.text
