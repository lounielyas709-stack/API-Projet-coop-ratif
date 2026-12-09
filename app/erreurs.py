class ErreurEntree(ValueError):
    """Entrée invalide : l'API répond 400 avec le message dans erreur."""


PARAMETRE_INVALIDE = "paramètre invalide"
OPERATION_INCONNUE = "l'opération est inconnue"
TYPE_INVALIDE = "la valeur n'est pas du type attendu par l'opération"

CODE_POSTAL_VIDE = "le code postal ne doit pas être vide"


MONTANT_NEGATIF = "le montant ne doit pas être négatif"
DEVISE_INCONNUE = "la devise est inconnue"


DISTANCE_NEGATIVE = "la distance ne doit pas être négative"
MASSE_NEGATIVE = "la masse ne doit pas être négative"
NOMBRE_NON_FINI = "le nombre doit être fini"
RESULTAT_TROP_GRAND = "le résultat est trop grand pour être calculé"

TEMPERATURE_SOUS_ZERO_ABSOLU = "la température ne peut pas être inférieure au zéro absolu"

TEXTE_VIDE = "le texte doit contenir au moins une lettre ou un chiffre"
MDP_VIDE = "le mot de passe ne peut pas être vide"

N_NEGATIF = "n doit être positif"
N_TROP_GRAND = "n doit être inférieur ou égal à 1000"
A_B_NEGATIF = "a et b doivent être positifs ou nuls"
A_B_NULS = "a et b ne peuvent pas être tous deux nuls"

PREMIER_TROP_GRAND = "n doit être inférieur ou égal à 1000000000000"
EMAIL_VIDE = "une adresse mail ne peut pas être vide"
