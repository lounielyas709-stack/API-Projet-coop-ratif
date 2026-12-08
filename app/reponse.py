VERSION = "1.1.0"


def repondre(resultat: object = None, erreur: str | None = None) -> dict:
    return {"resultat": resultat, "erreur": erreur, "version": VERSION}
