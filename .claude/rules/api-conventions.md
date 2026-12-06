---
paths:
  - "app/main.py"
---
# Conventions de l'API (chargées quand Claude travaille sur app/main.py)
- Une route : valider l'entrée (Pydantic), appeler `services` ou `repository`, répondre.
- Codes : 201 création, 404 identifiant inconnu, 409 conflit, 422 entrée invalide.
- Message d'erreur en français dans `detail`, sans donnée personnelle.
- Chaque nouvelle route a un test du cas normal et un test par code d'erreur.
