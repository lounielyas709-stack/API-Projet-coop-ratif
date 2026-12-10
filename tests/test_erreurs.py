from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.erreurs import PARAMETRE_INVALIDE, ErreurEntree
from app.main import app
from app.reponse import repondre


def _app_de_test() -> FastAPI:
    essai = FastAPI()
    essai.exception_handlers.update(app.exception_handlers)

    @essai.get("/essai")
    def route_essai(n: int):
        if n < 0:
            raise ErreurEntree("n doit être positif")
        return {"n": n}

    return essai


client_essai = TestClient(_app_de_test())


def test_entree_valide():
    assert client_essai.get("/essai", params={"n": 1}).status_code == 200


def test_erreur_entree_renvoie_400():
    r = client_essai.get("/essai", params={"n": -1})
    assert r.status_code == 400
    assert r.json() == repondre(erreur="n doit être positif")


def test_type_invalide_renvoie_400():
    r = client_essai.get("/essai", params={"n": "abc"})
    assert r.status_code == 400
    assert r.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_inconnue_renvoie_404():
    r = client_essai.get("/inconnue")
    assert r.status_code == 404
    assert r.json() == repondre(erreur="Not Found")


def test_mauvaise_methode_renvoie_405():
    r = client_essai.post("/essai", params={"n": 1})
    assert r.status_code == 405
    assert r.json() == repondre(erreur="Method Not Allowed")
    assert r.headers["allow"] == "GET"
