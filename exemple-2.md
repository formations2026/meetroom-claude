
# Documentation du projet MeetRoom

Application de réservation de salles de réunion.

---

## 1. Présentation du projet

Ce projet utilise **Python**, *FastAPI* et `PostgreSQL`.

> L'objectif est de développer une application sécurisée, performante et maintenable.

## 2. Technologies utilisées

| Technologie | Utilisation | Version |
|---|---|---|
| Python | Backend | 3.12 |
| FastAPI | API REST | 0.115 |
| PostgreSQL | Base de données | 17 |
| Docker | Conteneurisation | 27 |

---

## 3. Installation

### 3.1. Cloner le projet

```bash
git clone https://github.com/exemple/meetroom.git
cd meetroom
```

### 3.2. Installer les dépendances

```bash
pip install -r requirements.txt
```

## 4. Exemple de code Python

```python
def reserver_salle(nom: str, duree: int) -> dict:
    return {
        "salle": nom,
        "duree": duree,
        "statut": "confirmée"
    }

print(reserver_salle("Salle A", 60))
```

## 5. Règles de développement

- Respecter les conventions PEP 8.
- Documenter chaque fonction.
- Ne jamais stocker les mots de passe dans le code.
- Écrire des tests unitaires.

## 6. Liste des tâches

- [x] Initialiser le projet
- [x] Configurer la base de données
- [ ] Développer l'authentification
- [ ] Ajouter les tests unitaires
- [ ] Déployer l'application

## 7. Informations complémentaires

<details>
<summary>Afficher la structure du projet</summary>

```text
meetroom/
├── app/
│   ├── main.py
│   ├── models.py
│   └── routes.py
├── tests/
│   └── test_main.py
├── CLAUDE.md
├── requirements.txt
└── README.md
```

</details>

<details>
<summary>Afficher les commandes Docker</summary>

```bash
docker compose up -d
docker compose logs
docker compose down
```

</details>

## 8. Consignes importantes

> [!NOTE]
> Utiliser un environnement virtuel Python.

> [!TIP]
> Exécuter les tests après chaque modification.

> [!WARNING]
> Ne jamais publier le fichier `.env`.

> [!CAUTION]
> Ne pas supprimer les données de production.

## 9. Liens utiles

- [Documentation Python](https://docs.python.org/)
- [Documentation FastAPI](https://fastapi.tiangolo.com/)

## 10. Architecture

```mermaid
flowchart LR
    A[Utilisateur] --> B[API FastAPI]
    B --> C[Service de réservation]
    C --> D[(PostgreSQL)]
```

---

## 11. Mise en forme HTML

<strong>Texte en gras</strong>

<em>Texte en italique</em>

<mark>Texte surligné</mark>

<del>Texte supprimé</del>

H<sub>2</sub>O

X<sup>2</sup>

<hr/>

<p align="center">
    Documentation du projet MeetRoom
</p>


