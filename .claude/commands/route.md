---
description: Ajoute une route à l'API, en commençant par les tests
argument-hint: "<MÉTHODE /chemin> <ce que fait la route>"
---
Ajoute à MeetRoom la route suivante : $ARGUMENTS

Procède dans cet ordre, et montre-moi chaque étape :
1. Le plan en cinq lignes au plus : fichiers touchés, codes HTTP. Attends mon « ok ».
2. Les tests dans `tests/`, un par comportement et par code d'erreur. Lance-les : ils doivent échouer.
   Attends mon « ok » avant d'écrire le code.
3. Le code, en respectant AGENTS.md (SQL dans repository.py, règles dans services.py).
4. `pytest -q` et `ruff check .` : tout doit passer.
5. Un résumé : fichiers modifiés, et ce qui n'a pas été vérifié.
