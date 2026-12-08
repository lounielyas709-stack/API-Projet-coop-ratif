from fastapi import APIRouter
from pydantic import BaseModel

from app.outils.validation import code_postal, email_valide, mdp_robuste
from app.reponse import repondre

router = APIRouter(tags=["validation"])


class CorpsMdp(BaseModel):
    """Corps JSON de /mdp_robuste : le mot de passe ne passe jamais dans l'URL."""

    mdp: str


@router.get("/code_postal")
def route_code_postal(code: str):
    return {
        "code":code,
        "resultat": code_postal(code),
    }


@router.post("/mdp_robuste")
def route_mdp_robuste(corps: CorpsMdp):
    # on ne renvoie jamais le mot de passe dans la réponse
    return repondre(mdp_robuste(corps.mdp))


@router.get("/email_valide")
def route_email_valide(email: str):
    return repondre(email_valide(email))
