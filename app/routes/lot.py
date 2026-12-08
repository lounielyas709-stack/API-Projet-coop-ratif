from typing import Any

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.outils.lot import LOT_MAX, OPERATIONS, lot
from app.reponse import repondre

router = APIRouter(tags=["lot"])


class Lot(BaseModel):
    operation: str = Field(description="Une des opérations : " + ", ".join(OPERATIONS))
    # Any : une valeur du mauvais type a sa propre erreur au lieu de rejeter tout le lot
    valeurs: list[Any] = Field(min_length=1, max_length=LOT_MAX)

    model_config = {
        "json_schema_extra": {"examples": [{"operation": "factorielle", "valeurs": [3, 5, -1]}]}
    }


@router.post("/lot")
def route_lot(corps: Lot):
    return repondre(lot(corps.operation, corps.valeurs))
