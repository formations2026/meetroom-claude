"""Hook PostToolUse (Edit|Write) : passe ruff sur le fichier Python que Claude vient d'écrire.

Si ruff trouve un problème, le hook sort avec le code 2 : Claude lit le message et corrige.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

sys.stdin.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")


def trouver_ruff() -> str:
    """Le ruff de l'environnement du projet (Windows ou Linux), sinon celui du PATH."""
    projet = Path(os.environ.get("CLAUDE_PROJECT_DIR", "."))
    for candidat in (projet / ".venv/Scripts/ruff.exe", projet / ".venv/bin/ruff"):
        if candidat.exists():
            return str(candidat)
    return shutil.which("ruff") or "ruff"


appel = json.load(sys.stdin)
fichier = appel.get("tool_input", {}).get("file_path", "")
if not fichier.endswith(".py"):
    sys.exit(0)
resultat = subprocess.run(  # noqa: S603 - commande fixe, pas de shell
    [trouver_ruff(), "check", "--no-cache", fichier], capture_output=True, text=True
)
if resultat.returncode != 0:
    print(f"ruff signale des problèmes dans {fichier} :\n{resultat.stdout}", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
