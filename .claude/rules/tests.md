---
paths:
  - "tests/**/*.py"
---
# Conventions des tests (chargées quand Claude travaille dans tests/)
- Des noms en français qui disent le comportement : `test_refuse_un_chevauchement`.
- La fixture `client` de `tests/conftest.py` donne à chaque test une base neuve.
- Données fictives uniquement ; dates en 2030 pour rester dans le futur.
- Un test = un comportement ; plusieurs cas semblables : `pytest.mark.parametrize`.
