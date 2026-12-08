import math
from collections.abc import Callable

from app.erreurs import OPERATION_INCONNUE, TYPE_INVALIDE, ErreurEntree
from app.outils.conversion import celsius_fahrenheit, km_miles
from app.outils.math import est_premier, factorielle, fibonacci
from app.outils.texte import compter_voyelles, est_palindrome, inverser
from app.outils.validation import code_postal, email_valide

# limite basse : est_premier sur un grand nombre premier prend plusieurs dizaines de ms
LOT_MAX = 20

# opération -> (fonction, type attendu pour chaque valeur)
# mdp_robuste est exclue : un mot de passe ne doit pas être renvoyé dans la réponse
OPERATIONS: dict[str, tuple[Callable, type]] = {
    "factorielle": (factorielle, int),
    "est_premier": (est_premier, int),
    "fibonacci": (fibonacci, int),
    "est_palindrome": (est_palindrome, str),
    "compter_voyelles": (compter_voyelles, str),
    "inverser": (inverser, str),
    "celsius_fahrenheit": (celsius_fahrenheit, float),
    "km_miles": (km_miles, float),
    "email_valide": (email_valide, str),
    "code_postal": (code_postal, str),
}


def _bon_type(valeur: object, attendu: type) -> bool:
    # en Python, True est un int : on le refuse explicitement
    if isinstance(valeur, bool):
        return False
    # NaN et Infinity passent en JSON mais ne peuvent pas être renvoyés
    if isinstance(valeur, float) and not math.isfinite(valeur):
        return False
    if attendu is float:
        return isinstance(valeur, (int, float))
    return isinstance(valeur, attendu)


def _traiter_valeur(fonction: Callable, attendu: type, valeur: object) -> dict:
    if not _bon_type(valeur, attendu):
        # NaN et Infinity ne peuvent pas être renvoyés en JSON : null à la place
        if isinstance(valeur, float) and not math.isfinite(valeur):
            valeur = None
        return {"valeur": valeur, "resultat": None, "erreur": TYPE_INVALIDE}
    try:
        return {"valeur": valeur, "resultat": fonction(valeur), "erreur": None}
    except ErreurEntree as exc:
        return {"valeur": valeur, "resultat": None, "erreur": str(exc)}


def lot(operation: str, valeurs: list) -> list[dict]:
    if operation not in OPERATIONS:
        raise ErreurEntree(OPERATION_INCONNUE)

    fonction, attendu = OPERATIONS[operation]
    return [_traiter_valeur(fonction, attendu, valeur) for valeur in valeurs]
