import math

from app.erreurs import (
    DEVISE_INCONNUE,
    DISTANCE_NEGATIVE,
    MASSE_NEGATIVE,
    MONTANT_NEGATIF,
    NOMBRE_NON_FINI,
    RESULTAT_TROP_GRAND,
    TEMPERATURE_SOUS_ZERO_ABSOLU,
    ErreurEntree,
)

# 1 livre (lb) = 0,45359237 kg, valeur exacte
KG_PAR_LIVRE = 0.45359237

TAUX_DEVISE = {
    "USD": 1.10,
    "GBP": 0.85,
}


# NaN et Infinity sont acceptés comme nombres mais ne peuvent pas être renvoyés en JSON
def _verifier_fini(nombre: float) -> None:
    if not math.isfinite(nombre):
        raise ErreurEntree(NOMBRE_NON_FINI)


def _resultat_fini(resultat: float) -> float:
    if not math.isfinite(resultat):
        raise ErreurEntree(RESULTAT_TROP_GRAND)
    return round(resultat, 2)


def euros_devise(montant: float, devise: str) -> float:
    _verifier_fini(montant)
    if montant < 0:
        raise ErreurEntree(MONTANT_NEGATIF)

    devise = devise.upper()

    if devise not in TAUX_DEVISE:
        raise ErreurEntree(DEVISE_INCONNUE)

    return _resultat_fini(montant * TAUX_DEVISE[devise])


def km_miles(km: float) -> float:
    _verifier_fini(km)
    if km < 0:
        raise ErreurEntree(DISTANCE_NEGATIVE)
    return _resultat_fini(km / 1.609344)


def celsius_fahrenheit(celsius: float) -> float:
    _verifier_fini(celsius)
    if celsius < -273.15:
        raise ErreurEntree(TEMPERATURE_SOUS_ZERO_ABSOLU)
    return _resultat_fini(celsius * 9 / 5 + 32)


def kg_livres(kg: float) -> float:
    _verifier_fini(kg)
    if kg < 0:
        raise ErreurEntree(MASSE_NEGATIVE)
    return _resultat_fini(kg / KG_PAR_LIVRE)
