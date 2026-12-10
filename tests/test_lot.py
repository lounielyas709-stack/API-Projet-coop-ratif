import pytest
from fastapi.testclient import TestClient

from app.erreurs import (
    N_NEGATIF,
    N_TROP_GRAND,
    OPERATION_INCONNUE,
    PARAMETRE_INVALIDE,
    TEXTE_VIDE,
    TYPE_INVALIDE,
    ErreurEntree,
)
from app.main import app
from app.outils.lot import LOT_MAX, OPERATIONS, lot
from app.reponse import repondre

client = TestClient(app)


# --- la fonction ---


def test_lot_valide():
    assert lot("factorielle", [3, 5]) == [
        {"valeur": 3, "resultat": 6, "erreur": None},
        {"valeur": 5, "resultat": 120, "erreur": None},
    ]


def test_lot_avec_valeur_invalide():
    assert lot("factorielle", [3, -1]) == [
        {"valeur": 3, "resultat": 6, "erreur": None},
        {"valeur": -1, "resultat": None, "erreur": N_NEGATIF},
    ]


def test_lot_mauvais_type():
    assert lot("factorielle", ["3", True, 2.5, None]) == [
        {"valeur": v, "resultat": None, "erreur": TYPE_INVALIDE} for v in ["3", True, 2.5, None]
    ]


def test_lot_float_accepte_un_entier():
    assert lot("km_miles", [0, 10.0]) == [
        {"valeur": 0, "resultat": 0, "erreur": None},
        {"valeur": 10.0, "resultat": 6.21, "erreur": None},
    ]


def test_lot_operation_inconnue():
    with pytest.raises(ErreurEntree):
        lot("diviser", [1])


def test_lot_sans_mdp_robuste():
    assert "mdp_robuste" not in OPERATIONS


# --- la route ---


@pytest.mark.parametrize(
    ("operation", "valeur", "attendu"),
    [
        ("factorielle", 5, 120),
        ("est_premier", 7, True),
        ("fibonacci", 10, 55),
        ("est_palindrome", "kayak", True),
        ("compter_voyelles", "bonjour", 3),
        ("inverser", "abc", "cba"),
        ("celsius_fahrenheit", 100, 212.0),
        ("km_miles", 10, 6.21),
        ("email_valide", "alex@mail.fr", True),
        ("code_postal", "75001", True),
    ],
)
def test_route_lot_chaque_operation(operation, valeur, attendu):
    r = client.post("/lot", json={"operation": operation, "valeurs": [valeur]})
    assert r.status_code == 200
    assert r.json() == repondre([{"valeur": valeur, "resultat": attendu, "erreur": None}])


def test_route_lot_valide():
    r = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5]})
    assert r.status_code == 200
    assert r.json() == repondre(
        [
            {"valeur": 3, "resultat": 6, "erreur": None},
            {"valeur": 5, "resultat": 120, "erreur": None},
        ]
    )


def test_route_lot_avec_valeur_invalide():
    r = client.post("/lot", json={"operation": "factorielle", "valeurs": [3, 5, -1]})
    assert r.status_code == 200
    assert r.json() == repondre(
        [
            {"valeur": 3, "resultat": 6, "erreur": None},
            {"valeur": 5, "resultat": 120, "erreur": None},
            {"valeur": -1, "resultat": None, "erreur": N_NEGATIF},
        ]
    )


def test_route_lot_fibonacci():
    r = client.post("/lot", json={"operation": "fibonacci", "valeurs": [0, 10, -1, 1001]})
    assert r.status_code == 200
    assert r.json() == repondre(
        [
            {"valeur": 0, "resultat": 0, "erreur": None},
            {"valeur": 10, "resultat": 55, "erreur": None},
            {"valeur": -1, "resultat": None, "erreur": N_NEGATIF},
            {"valeur": 1001, "resultat": None, "erreur": N_TROP_GRAND},
        ]
    )


def test_route_lot_mauvais_type_et_texte_vide():
    r = client.post("/lot", json={"operation": "inverser", "valeurs": ["ab", 12, " "]})
    assert r.status_code == 200
    assert r.json() == repondre(
        [
            {"valeur": "ab", "resultat": "ba", "erreur": None},
            {"valeur": 12, "resultat": None, "erreur": TYPE_INVALIDE},
            {"valeur": " ", "resultat": None, "erreur": TEXTE_VIDE},
        ]
    )


def test_route_lot_nan_et_infini():
    r = client.post(
        "/lot",
        content='{"operation": "km_miles", "valeurs": [NaN, Infinity]}',
        headers={"Content-Type": "application/json"},
    )
    assert r.status_code == 200
    assert r.json() == repondre(
        [
            {"valeur": None, "resultat": None, "erreur": TYPE_INVALIDE},
            {"valeur": None, "resultat": None, "erreur": TYPE_INVALIDE},
        ]
    )


def test_route_lot_operation_inconnue():
    r = client.post("/lot", json={"operation": "diviser", "valeurs": [1]})
    assert r.status_code == 400
    assert r.json() == repondre(erreur=OPERATION_INCONNUE)


@pytest.mark.parametrize(
    "corps",
    [
        {"operation": "factorielle", "valeurs": []},
        {"operation": "factorielle", "valeurs": [1] * (LOT_MAX + 1)},
        {"operation": "factorielle", "valeurs": 3},
        {"operation": "factorielle"},
        {"valeurs": [1]},
    ],
)
def test_route_lot_corps_invalide(corps):
    r = client.post("/lot", json=corps)
    assert r.status_code == 400
    assert r.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_lot_a_la_limite():
    r = client.post("/lot", json={"operation": "est_premier", "valeurs": [7] * LOT_MAX})
    assert r.status_code == 200
    assert len(r.json()["resultat"]) == LOT_MAX


def test_route_lot_get_interdit():
    assert client.get("/lot").status_code == 405
