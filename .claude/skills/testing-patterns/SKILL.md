---
name: testing-patterns
description: Comment écrire les tests pytest de MeetRoom (fixture client, cas limites des créneaux, noms en français). À utiliser dès qu'il faut écrire ou compléter des tests.
---
# Écrire les tests de MeetRoom

## Le gabarit
```python
def test_<comportement_en_francais>(client) -> None:
    # Préparer : créer ce dont le test a besoin, par l'API
    client.post("/bookings", json={...})
    # Agir : un seul appel
    reponse = client.post("/bookings", json={...})
    # Vérifier : le code HTTP, puis le contenu
    assert reponse.status_code == 409
```

## Les cas limites d'un créneau (10 h-11 h déjà réservé)
| Nouveau créneau | Cas | Attendu |
|---|---|---|
| 11 h-12 h | bout à bout | 201 |
| 9 h-10 h | bout à bout, avant | 201 |
| 10 h 30-11 h 30 | chevauchement partiel | 409 |
| 10 h 15-10 h 45 | inclus dans l'existant | 409 |
| 9 h-12 h | englobe l'existant | 409 |
| 10 h-11 h | identique | 409 |
| 10 h-11 h, autre salle | autre salle | 201 |

## À ne pas faire
- Ne pas écrire dans la base directement : passer par l'API.
- Ne pas modifier un test existant pour le faire passer.

## Pour finir
Lancer `pytest -q` et dire combien de tests ont été ajoutés.
