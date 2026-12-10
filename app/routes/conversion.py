from fastapi import APIRouter

from app.outils.conversion import celsius_fahrenheit, euros_devise, kg_livres, km_miles
from app.reponse import repondre

router = APIRouter(tags=["conversion"])


@router.get("/euros_devise")
def route_euros_devise(montant: float, devise: str):
    return repondre(euros_devise(montant, devise))


@router.get("/km_miles")
def route_km_miles(km: float):
    return repondre(km_miles(km))


@router.get("/celsius_fahrenheit")
def route_celsius_fahrenheit(celsius: float):
    return repondre(celsius_fahrenheit(celsius))


@router.get("/kg_livres")
def route_kg_livres(kg: float):
    return repondre(kg_livres(kg))
