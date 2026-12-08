from fastapi import APIRouter

from app.outils.validation import code_postal, email_valide, mdp_robuste
from app.reponse import repondre

router = APIRouter(tags=["validation"])

@router.get("/code_postal")
def route_code_postal(code: str):
    return {
        "code":code,
        "resultat": code_postal(code),
    }


@router.get("/mdp_robuste")
def route_mdp_robuste(mdp: str):
    return {"mdp": mdp, "resultat": mdp_robuste(mdp)}


@router.get("/email_valide")
def route_email_valide(email: str):
    return repondre(email_valide(email))
