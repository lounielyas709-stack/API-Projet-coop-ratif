from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

from app.erreurs import PARAMETRE_INVALIDE, ErreurEntree
from app.reponse import VERSION, repondre
from app.routes import conversion, lot, math, texte, validation

app = FastAPI(title="Mini API", version=VERSION)

app.include_router(math.router)
app.include_router(texte.router)
app.include_router(conversion.router)
app.include_router(validation.router)
app.include_router(lot.router)


@app.exception_handler(ErreurEntree)
async def entree_invalide(request: Request, exc: ErreurEntree):
    return JSONResponse(status_code=400, content=repondre(erreur=str(exc)))


# FastAPI répond 422 par défaut, le sujet demande 400
@app.exception_handler(RequestValidationError)
async def type_invalide(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=400, content=repondre(erreur=PARAMETRE_INVALIDE))


# route inconnue (404) ou mauvaise méthode (405)
@app.exception_handler(HTTPException)
async def erreur_http(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=repondre(erreur=exc.detail),
        headers=exc.headers,
    )


@app.get("/sante")
def sante():
    return repondre("ok")
