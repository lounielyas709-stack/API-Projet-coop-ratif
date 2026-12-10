from fastapi import APIRouter
from pydantic import BaseModel

from app.outils.validation import code_postal, email_valide, mdp_robuste
from app.reponse import repondre

router = APIRouter(tags=["validation"])


class CorpsMdp(BaseModel):
    """Corps JSON de /mdp_robuste : jamais dans l'URL, jamais renvoyé dans la réponse."""

    mdp: str


@router.get("/code_postal")
def route_code_postal(code: str):
    return repondre(code_postal(code))


@router.post("/mdp_robuste")
def route_mdp_robuste(corps: CorpsMdp):
    return repondre(mdp_robuste(corps.mdp))


@router.get("/email_valide")
def route_email_valide(email: str):
    return repondre(email_valide(email))
