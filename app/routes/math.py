from fastapi import APIRouter

from app.outils.math import est_premier, factorielle, fibonacci, pgcd
from app.reponse import repondre

router = APIRouter(tags=["math"])


@router.get("/factorielle")
def route_factorielle(n: int):
    return repondre(factorielle(n))


@router.get("/est_premier")
def route_est_premier(n: int):
    return repondre(est_premier(n))


@router.get("/pgcd")
def route_pgcd(a: int, b: int):
    return repondre(pgcd(a, b))


@router.get("/fibonacci")
def route_fibonacci(n: int):
    return repondre(fibonacci(n))
