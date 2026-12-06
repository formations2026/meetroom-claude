"""Point d'entrée de l'API MeetRoom."""

import sqlite3
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

from app import repository
from app.db import obtenir_connexion
from app.schemas import Salle

app = FastAPI(title="MeetRoom")
Connexion = Annotated[sqlite3.Connection, Depends(obtenir_connexion)]


@app.get("/health")
def health() -> dict[str, str]:
    """Indique que l'API répond."""
    return {"status": "ok"}


@app.get("/rooms", response_model=list[Salle])
def lister_salles(conn: Connexion) -> list[dict]:
    """Liste les salles."""
    return repository.lister_salles(conn)


@app.get("/rooms/{room_id}", response_model=Salle)
def lire_salle(room_id: int, conn: Connexion) -> dict:
    """Renvoie une salle, ou 404 si elle n'existe pas."""
    salle = repository.trouver_salle(conn, room_id)
    if salle is None:
        raise HTTPException(status_code=404, detail="Salle introuvable")
    return salle
