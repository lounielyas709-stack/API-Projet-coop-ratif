VERSION = "1.1.0"


def repondre(resultat: object = None, erreur: str | None = None) -> dict:
    """Format commun à toutes les réponses de l'API, erreurs comprises."""
    return {"resultat": resultat, "erreur": erreur, "version": VERSION}
