import pytest
from fastapi.testclient import TestClient

from app.erreurs import (
    A_B_NEGATIF,
    A_B_NULS,
    N_NEGATIF,
    N_TROP_GRAND,
    PARAMETRE_INVALIDE,
    PREMIER_TROP_GRAND,
    ErreurEntree,
)
from app.main import app
from app.outils.math import (
    FACTORIELLE_MAX,
    FIBONACCI_MAX,
    PREMIER_MAX,
    est_premier,
    factorielle,
    fibonacci,
    pgcd,
)
from app.reponse import repondre

client = TestClient(app)


def test_factorielle_de_5():
    assert factorielle(5) == 120


def test_factorielle_de_0():
    assert factorielle(0) == 1


def test_factorielle_negative():
    with pytest.raises(ErreurEntree):
        factorielle(-1)


def test_factorielle_a_la_limite():
    assert factorielle(FACTORIELLE_MAX) > 0


def test_factorielle_trop_grand():
    with pytest.raises(ErreurEntree):
        factorielle(FACTORIELLE_MAX + 1)


def test_route_factorielle_de_5():
    reponse = client.get("/factorielle?n=5")
    assert reponse.status_code == 200
    assert reponse.json() == repondre(120)


def test_route_factorielle_negative():
    reponse = client.get("/factorielle?n=-1")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=N_NEGATIF)


def test_route_factorielle_trop_grand():
    reponse = client.get("/factorielle?n=1001")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=N_TROP_GRAND)


def test_est_premier_2():
    assert est_premier(2)


def test_est_premier_7():
    assert est_premier(7)


def test_est_premier_9():
    assert not est_premier(9)


def test_est_premier_0_1():
    assert not est_premier(0)
    assert not est_premier(1)


def test_est_premier_negatif():
    with pytest.raises(ErreurEntree):
        est_premier(-1)


def test_est_premier_trop_grand():
    with pytest.raises(ErreurEntree):
        est_premier(PREMIER_MAX + 1)


def test_route_est_premier_7():
    reponse = client.get("/est_premier?n=7")
    assert reponse.status_code == 200
    assert reponse.json() == repondre(True)


def test_route_est_premier_negatif():
    reponse = client.get("/est_premier?n=-1")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=N_NEGATIF)


def test_route_est_premier_trop_grand():
    reponse = client.get("/est_premier?n=1000000000001")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PREMIER_TROP_GRAND)


def test_pgcd_12_et_18():
    assert pgcd(12, 18) == 6


def test_pgcd_5_et_7():
    assert pgcd(5, 7) == 1


def test_pgcd_0_et_5():
    assert pgcd(0, 5) == 5


def test_pgcd_a_negatif():
    with pytest.raises(ErreurEntree):
        pgcd(-4, 6)


def test_pgcd_b_negatif():
    with pytest.raises(ErreurEntree):
        pgcd(4, -6)


def test_pgcd_deux_nuls():
    with pytest.raises(ErreurEntree):
        pgcd(0, 0)


def test_route_pgcd():
    reponse = client.get("/pgcd?a=12&b=18")
    assert reponse.status_code == 200
    assert reponse.json() == repondre(6)


def test_route_pgcd_a_negatif():
    reponse = client.get("/pgcd?a=-4&b=6")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=A_B_NEGATIF)


def test_route_pgcd_nuls():
    reponse = client.get("/pgcd?a=0&b=0")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=A_B_NULS)


def test_fibonacci_de_10():
    assert fibonacci(10) == 55


def test_fibonacci_0_et_1():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1


def test_fibonacci_a_la_limite():
    n = FIBONACCI_MAX
    assert fibonacci(n) == fibonacci(n - 1) + fibonacci(n - 2)


def test_fibonacci_negatif():
    with pytest.raises(ErreurEntree):
        fibonacci(-1)


def test_fibonacci_trop_grand():
    with pytest.raises(ErreurEntree):
        fibonacci(FIBONACCI_MAX + 1)


def test_route_fibonacci_de_10():
    reponse = client.get("/fibonacci?n=10")
    assert reponse.status_code == 200
    assert reponse.json() == repondre(55)


def test_route_fibonacci_a_la_limite():
    reponse = client.get("/fibonacci?n=1000")
    assert reponse.status_code == 200
    assert reponse.json() == repondre(fibonacci(1000))


def test_route_fibonacci_negatif():
    reponse = client.get("/fibonacci?n=-1")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=N_NEGATIF)


def test_route_fibonacci_trop_grand():
    reponse = client.get("/fibonacci?n=1001")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=N_TROP_GRAND)


def test_route_factorielle_sans_parametre():
    reponse = client.get("/factorielle")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_est_premier_sans_parametre():
    reponse = client.get("/est_premier")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_pgcd_sans_parametre():
    reponse = client.get("/pgcd", params={"a": 12})
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)


def test_route_fibonacci_sans_parametre():
    reponse = client.get("/fibonacci")
    assert reponse.status_code == 400
    assert reponse.json() == repondre(erreur=PARAMETRE_INVALIDE)
