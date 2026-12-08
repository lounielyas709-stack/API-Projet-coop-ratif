from fastapi.testclient import TestClient

from app.main import app
from app.reponse import VERSION

client = TestClient(app)


def test_sante():
    r = client.get("/sante")
    assert r.status_code == 200
    assert r.json() == {"resultat": "ok", "erreur": None, "version": VERSION}
