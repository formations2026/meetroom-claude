# CLAUDE.md — MeetRoom

@AGENTS.md

## Propre à Claude Code
- Toute tâche qui touche plus de deux fichiers commence en mode plan : attendre mon accord.
- Après chaque modification de code, lancer les tests :
  `.venv/Scripts/python -m pytest -q` (Windows) ou `.venv/bin/python -m pytest -q` (Linux, macOS).
- Répondre en français, en phrases courtes.
