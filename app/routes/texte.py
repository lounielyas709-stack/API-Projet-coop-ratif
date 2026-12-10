from fastapi import APIRouter

from app.outils.texte import compter_mots, compter_voyelles, est_palindrome, inverser
from app.reponse import repondre

router = APIRouter(tags=["texte"])


@router.get("/est_palindrome")
def route_est_palindrome(texte: str):
    return repondre(est_palindrome(texte))


@router.get("/compter_voyelles")
def route_compter_voyelles(texte: str):
    return repondre(compter_voyelles(texte))


@router.get("/inverser")
def route_inverser(texte: str):
    return repondre(inverser(texte))


@router.get("/compter_mots")
def route_compter_mots(texte: str):
    return repondre(compter_mots(texte))
