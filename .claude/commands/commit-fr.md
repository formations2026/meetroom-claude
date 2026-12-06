---
description: Fait un commit en français, au format conventionnel
allowed-tools: Bash(git status *), Bash(git diff *), Bash(git add *), Bash(git commit *)
---
Regarde `git status` puis `git diff`.

1. Si les tests n'ont pas tourné depuis la dernière modification, lance-les ; s'ils échouent, arrête-toi.
2. Écris UN message en français au format `type(portée): résumé` (feat, fix, test, docs, refactor,
   chore), 72 caractères au plus, puis une ligne vide et deux ou trois lignes qui disent POURQUOI.
3. Ne mentionne aucun outil d'IA dans le message.
4. Fais le commit. N'exécute jamais `git push`.

Précision éventuelle : $ARGUMENTS
