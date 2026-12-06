# AGENTS.md — MeetRoom

Les règles du projet, lues par les assistants de code (Claude Code, Copilot, Cursor…).
Ce fichier est versionné et relu en pull request, comme le code.

## Le projet
API de réservation de salles de réunion pour l'entreprise fictive Novaline.
Python 3.11 ou plus, FastAPI, SQLite (module `sqlite3` de la bibliothèque standard).

## Où est quoi
- `app/main.py` : les routes HTTP, minces (valider, appeler, répondre)
- `app/services.py` : les règles métier, sans FastAPI ni SQL
- `app/repository.py` : le seul fichier qui contient du SQL
- `app/schemas.py` : les modèles Pydantic d'entrée et de sortie
- `tests/` : pytest, un fichier par fonctionnalité

## Commandes
- Installer : `pip install -r requirements-dev.txt`
- Lancer : `uvicorn app.main:app --reload`
- Tester : `pytest -q`
- Qualité : `ruff check .`

## Règles de code
- Typage partout ; docstring en français sur chaque fonction publique
- SQL paramétré uniquement (`?`), jamais de f-string ni de concaténation
- Dates au format ISO 8601, stockées et comparées en UTC
- Une règle métier = au moins un test
- Aucune nouvelle dépendance sans me le demander

## Interdits
- Ne jamais lire ni afficher `.env`
- Ne jamais modifier un test existant pour le faire passer : signaler le désaccord
- Ne jamais lancer `git push`

## Terminé veut dire
1. `pytest -q` passe et `ruff check .` ne signale rien
2. Résumer les fichiers modifiés et dire ce qui n'a pas été vérifié
