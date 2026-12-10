import pytest
from fastapi.testclient import TestClient

from app.erreurs import (
    DEVISE_INCONNUE,
    DISTANCE_NEGATIVE,
    MASSE_NEGATIVE,
    MONTANT_NEGATIF,
    NOMBRE_NON_FINI,
    PARAMETRE_INVALIDE,
    RESULTAT_TROP_GRAND,
    TEMPERATURE_SOUS_ZERO_ABSOLU,
    ErreurEntree,
)
from app.main import app
from app.outils.conversion import celsius_fahrenheit, euros_devise, kg_livres, km_miles
from app.reponse import repondre


def test_celsius_fahrenheit_zero():
    assert celsius_fahrenheit(0) == 32


def test_celsius_fahrenheit_cent():
    assert celsius_fahrenheit(100) == 212


def test_celsius_fahrenheit_moins_quarante():
    assert celsius_fahrenheit(-40) == -40


def test_celsius_fahrenheit_zero_absolu():
    assert celsius_fahrenheit(-273.15) == -459.67


def test_celsius_fahrenheit_temperature_trop_basse():
    with pytest.raises(ErreurEntree) as exc_info:
        celsius_fahrenheit(-300)

    assert str(exc_info.value) == TEMPERATURE_SOUS_ZERO_ABSOLU


client = TestClient(app)

# Tests de la fonction euros_devise


def test_euros_devise_usd():
    assert euros_devise(100, "USD") == 110.0


def test_euros_devise_zero_en_minuscules():
    assert euros_devise(0, "usd") == 0.0


def test_euros_devise_montant_negatif():
    with pytest.raises(ErreurEntree) as exc_info:
        euros_devise(-10, "USD")

    assert str(exc_info.value) == MONTANT_NEGATIF


def test_euros_devise_devise_inconnue():
    with pytest.raises(ErreurEntree) as exc_info:
        euros_devise(100, "XYZ")

    assert str(exc_info.value) == DEVISE_INCONNUE


# Tests de la route HTTP


def test_route_euros_devise_succes():
    reponse = client.get("/euros_devise?montant=100&devise=USD")

    assert reponse.status_code == 200
    assert reponse.json() == repondre(110.0)


def test_route_euros_devise_montant_negatif():
    reponse = client.get("/euros_devise?montant=-10&devise=USD")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=MONTANT_NEGATIF)


def test_route_euros_devise_devise_inconnue():
    reponse = client.get("/euros_devise?montant=100&devise=XYZ")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=DEVISE_INCONNUE)


def test_route_euros_devise_devise_absente():
    reponse = client.get("/euros_devise?montant=100")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_km_miles_dix():
    assert km_miles(10) == 6.21


def test_km_miles_marathon():
    assert km_miles(42.195) == 26.22


def test_km_miles_zero():
    assert km_miles(0) == 0


def test_km_miles_negatif():
    with pytest.raises(ErreurEntree) as exc_info:
        km_miles(-5)

    assert str(exc_info.value) == DISTANCE_NEGATIVE


def test_route_km_miles():
    reponse = client.get("/km_miles?km=10")

    assert reponse.status_code == 200
    assert reponse.json() == repondre(6.21)


def test_route_km_miles_negatif():
    reponse = client.get("/km_miles?km=-5")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=DISTANCE_NEGATIVE)


def test_route_celsius_fahrenheit():
    reponse = client.get("/celsius_fahrenheit?celsius=100")

    assert reponse.status_code == 200
    assert reponse.json() == repondre(212.0)


def test_route_celsius_fahrenheit_temperature_trop_basse():
    reponse = client.get("/celsius_fahrenheit?celsius=-300")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=TEMPERATURE_SOUS_ZERO_ABSOLU)


def test_kg_livres_dix():
    assert kg_livres(10) == 22.05


def test_kg_livres_zero():
    assert kg_livres(0) == 0


def test_kg_livres_une_livre():
    assert kg_livres(0.45359237) == 1


def test_kg_livres_negatif():
    with pytest.raises(ErreurEntree) as exc_info:
        kg_livres(-1)

    assert str(exc_info.value) == MASSE_NEGATIVE


def test_route_kg_livres():
    reponse = client.get("/kg_livres?kg=10")

    assert reponse.status_code == 200
    assert reponse.json() == repondre(22.05)


def test_route_kg_livres_zero():
    reponse = client.get("/kg_livres?kg=0")

    assert reponse.status_code == 200
    assert reponse.json() == repondre(0.0)


def test_route_kg_livres_negatif():
    reponse = client.get("/kg_livres?kg=-1")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=MASSE_NEGATIVE)


def test_route_kg_livres_pas_un_nombre():
    reponse = client.get("/kg_livres?kg=abc")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


# Nombres non finis et débordements (#37)

NON_FINIS = [float("nan"), float("inf"), float("-inf")]


@pytest.mark.parametrize("nombre", NON_FINIS)
@pytest.mark.parametrize("fonction", [km_miles, celsius_fahrenheit, kg_livres])
def test_conversion_nombre_non_fini(fonction, nombre):
    with pytest.raises(ErreurEntree) as exc_info:
        fonction(nombre)

    assert str(exc_info.value) == NOMBRE_NON_FINI


@pytest.mark.parametrize("nombre", NON_FINIS)
def test_euros_devise_nombre_non_fini(nombre):
    with pytest.raises(ErreurEntree) as exc_info:
        euros_devise(nombre, "USD")

    assert str(exc_info.value) == NOMBRE_NON_FINI


def test_celsius_fahrenheit_deborde():
    with pytest.raises(ErreurEntree) as exc_info:
        celsius_fahrenheit(1e308)

    assert str(exc_info.value) == RESULTAT_TROP_GRAND


def test_conversion_tres_grand_nombre_fini():
    assert km_miles(1e308) == round(1e308 / 1.609344, 2)


@pytest.mark.parametrize(
    "url",
    [
        "/km_miles?km=nan",
        "/km_miles?km=inf",
        "/km_miles?km=1e400",
        "/celsius_fahrenheit?celsius=-inf",
        "/kg_livres?kg=nan",
        "/euros_devise?montant=nan&devise=USD",
    ],
)
def test_route_conversion_nombre_non_fini(url):
    reponse = client.get(url)

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=NOMBRE_NON_FINI)


def test_route_celsius_fahrenheit_deborde():
    reponse = client.get("/celsius_fahrenheit?celsius=1e308")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=RESULTAT_TROP_GRAND)


def test_route_euros_devise_montant_absent():
    reponse = client.get("/euros_devise?devise=USD")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_km_miles_sans_parametre():
    reponse = client.get("/km_miles")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_celsius_fahrenheit_sans_parametre():
    reponse = client.get("/celsius_fahrenheit")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_kg_livres_sans_parametre():
    reponse = client.get("/kg_livres")

    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)
