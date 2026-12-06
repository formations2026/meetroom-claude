"""Hook PreToolUse (Bash) : bloque les commandes dangereuses AVANT qu'elles partent.

Claude Code envoie l'appel d'outil en JSON sur l'entrée standard.
Code de sortie 2 = l'appel est bloqué, et le message (stderr) est renvoyé à Claude.
Le texte d'un message de commit (git commit -m "...") n'est pas examiné : il peut citer .env.
"""

import json
import re
import sys

sys.stdin.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

MESSAGE = re.compile(r"-m\s+(\"[^\"]*\"|'[^']*')")
INTERDITS = {
    r"\brm\s+-rf\b": "rm -rf est interdit dans ce dépôt",
    r"\bgit\s+push\b": "le push est fait par un humain, après relecture",
    r"\.env\b": "le fichier .env contient des secrets : ne pas le lire",
    r"\bpip\s+install\b": "pas de nouvelle dépendance sans accord : proposer, ne pas installer",
}

appel = json.load(sys.stdin)
commande = appel.get("tool_input", {}).get("command", "")
sans_message = MESSAGE.sub("-m <message>", commande)
for motif, raison in INTERDITS.items():
    if re.search(motif, sans_message):
        print(f"Bloqué par garde.py : {raison} (commande : {commande})", file=sys.stderr)
        sys.exit(2)
sys.exit(0)
