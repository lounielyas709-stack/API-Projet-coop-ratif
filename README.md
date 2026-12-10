# Mini API

[![CI](https://github.com/lounielyas709-stack/API-Projet-coop-ratif/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/lounielyas709-stack/API-Projet-coop-ratif/actions/workflows/ci.yml)

API FastAPI de petits outils : math, texte, conversion et validation.

## Installation

```bash
git clone https://github.com/lounielyas709-stack/API-Projet-coop-ratif.git
cd API-Projet-coop-ratif
python -m venv .venv
source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## Lancement

```bash
uvicorn app.main:app --reload
```

Documentation interactive : http://localhost:8000/docs

## Utilisation

```bash
curl http://localhost:8000/sante
# {"resultat":"ok","erreur":null,"version":"1.1.0"}
```

| Module | Routes |
|---|---|
| math | `/factorielle?n=`, `/est_premier?n=`, `/pgcd?a=&b=`, `/fibonacci?n=` |
| texte | `/est_palindrome?texte=`, `/compter_voyelles?texte=`, `/inverser?texte=`, `/compter_mots?texte=` |
| conversion | `/celsius_fahrenheit?celsius=`, `/km_miles?km=`, `/kg_livres?kg=`, `/euros_devise?montant=&devise=USD` |
| validation | `/email_valide?email=`, `POST /mdp_robuste`, `/code_postal?code=` |
| lot | `POST /lot` |

`POST /lot` applique une opération à une liste de valeurs (20 au maximum). Chaque valeur a son propre résultat ou sa propre erreur, sans faire échouer le lot. Une opération inconnue renvoie 400.

```bash
curl -X POST http://localhost:8000/lot -H "Content-Type: application/json" \
  -d '{"operation": "factorielle", "valeurs": [3, -1]}'
# {"resultat":[{"valeur":3,"resultat":6,"erreur":null},
#              {"valeur":-1,"resultat":null,"erreur":"n doit être positif"}],
#  "erreur":null,"version":"1.1.0"}
```

Opérations disponibles : `factorielle`, `est_premier`, `fibonacci`, `est_palindrome`, `compter_voyelles`, `inverser`, `celsius_fahrenheit`, `km_miles`, `email_valide`, `code_postal`. `mdp_robuste` n'en fait pas partie, pour ne jamais renvoyer un mot de passe.

Toutes les réponses ont le même format, erreurs comprises : `{"resultat": ..., "erreur": null, "version": "1.1.0"}`. En cas d'erreur, `resultat` vaut `null` et `erreur` contient le message. Le code HTTP reste le bon : 400 pour une entrée invalide, 404 pour une route inconnue.

### Passage des paramètres

Une seule convention : les routes `GET` reçoivent leurs paramètres dans la requête (`?nom=valeur`), jamais dans le chemin.

```bash
curl "http://localhost:8000/factorielle?n=5"
curl "http://localhost:8000/pgcd?a=12&b=18"
curl "http://localhost:8000/euros_devise?montant=100&devise=USD"
```

Seules exceptions : les routes `POST`, `/mdp_robuste` et `/lot`, dont les données passent dans le corps JSON. Pour `/mdp_robuste`, c'est une question de sécurité : une URL se retrouve dans les logs du serveur et dans l'historique du navigateur, donc un mot de passe n'y passe jamais. Il n'est pas non plus renvoyé dans la réponse.

```bash
curl -X POST http://localhost:8000/mdp_robuste \
  -H "Content-Type: application/json" \
  -d '{"mdp": "Abc12345!"}'
# {"resultat":true,"erreur":null,"version":"1.1.0"}
```

## Tests

```bash
ruff check .
pytest --cov=app --cov-fail-under=80
```

## Structure

```
app/
├── main.py      assemble les routeurs, /sante, gestion des erreurs
├── erreurs.py   exception ErreurEntree et messages, partagé par tous
├── reponse.py   format commun des réponses (repondre) et VERSION
├── outils/      fonctions pures, un fichier par module
└── routes/      un APIRouter par module
tests/           un fichier de test par module
```

Une fonction de `app/outils/` lève `ErreurEntree` sur entrée invalide, `main.py` la transforme en 400 : pas de `try/except` dans les routes.

## Contribuer

Une issue par fonction, une branche par issue, une pull request par branche. Personne ne pousse sur `main` : CI verte et une approbation avant de fusionner.

### Branches

`type/numéro-description`, en minuscules, mots séparés par des tirets. Le numéro est celui de l'issue.

```
feat/3-factorielle
fix/18-division-par-zero
docs/21-readme-installation
```

### Commits

Format Conventional Commits : `type(portée): description à l'impératif`, en français, sans majuscule ni point final. La portée est le module ou le fichier concerné.

```
feat(math): ajoute la route /factorielle
fix(math): renvoie 400 si n est négatif
test(texte): couvre la chaîne vide
docs(readme): détaille l'installation
```

| Type | Usage |
|---|---|
| `feat` | nouvelle fonctionnalité |
| `fix` | correction de bug |
| `test` | ajout de tests |
| `docs` | documentation |
| `refactor` | réorganisation sans effet sur le comportement |
| `ci` | GitHub Actions |
| `chore` | maintenance, configuration |

### Pull requests

Le titre reprend le format des commits, la description contient `Closes #numéro` pour fermer l'issue à la fusion.

### Code

| Élément | Convention | Exemple |
|---|---|---|
| Fonction d'un module | nom du sujet, `snake_case`, en français | `factorielle`, `est_premier` |
| Route | même nom que la fonction | `/factorielle?n=`, `/est_palindrome?texte=` |
| Fonction de route | `route_` + nom de la fonction | `route_factorielle` |
| Test | `test_` + fonction + cas | `test_factorielle_negative` |
| Message d'erreur | constante en majuscules dans `app/erreurs.py` | `PARAMETRE_INVALIDE` |
| Réponse JSON | `repondre()` de `app/reponse.py` | `return repondre(factorielle(n))` |

## Équipe

| Membre | Module | Validation |
|---|---|---|
| Elyas | math | `email_valide` |
| Alex | texte | `mdp_robuste` |
| Arsène | conversion | `code_postal` |
