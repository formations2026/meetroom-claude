"""Point d'entrée de l'API MeetRoom."""

import sqlite3
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException, Query

from app import repository, services
from app.db import obtenir_connexion
from app.schemas import (
    DemandeAttente,
    InscriptionAttente,
    NouvelleReservation,
    Reservation,
    Salle,
)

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


@app.get("/rooms/{room_id}/bookings", response_model=list[Reservation])
def lister_reservations(room_id: int, conn: Connexion) -> list[dict]:
    """Liste les réservations d'une salle, ou 404 si la salle n'existe pas."""
    if repository.trouver_salle(conn, room_id) is None:
        raise HTTPException(status_code=404, detail="Salle introuvable")
    return repository.reservations_de_salle(conn, room_id)


@app.post("/bookings", response_model=Reservation, status_code=201)
def reserver(demande: NouvelleReservation, conn: Connexion) -> dict:
    """Réserve une salle : 404 si elle n'existe pas, 409 si le créneau est déjà pris."""
    if repository.trouver_salle(conn, demande.room_id) is None:
        raise HTTPException(status_code=404, detail="Salle introuvable")
    existantes = repository.reservations_de_salle(conn, demande.room_id)
    if not services.salle_libre(existantes, demande.start_at, demande.end_at):
        raise HTTPException(status_code=409, detail="La salle est déjà réservée sur ce créneau")
    debut, fin = services.en_utc(demande.start_at), services.en_utc(demande.end_at)
    nouvel_id = repository.creer_reservation(conn, demande.room_id, demande.title, debut, fin)
    return {**demande.model_dump(), "id": nouvel_id}


@app.get("/bookings/search", response_model=list[Reservation])
def chercher(q: Annotated[str, Query(min_length=1, max_length=50)], conn: Connexion) -> list[dict]:
    """Cherche les réservations par titre (de 1 à 50 caractères)."""
    return repository.chercher_reservations(conn, q)


@app.post("/rooms/{room_id}/waitlist", response_model=InscriptionAttente, status_code=201)
def s_inscrire(
    room_id: int,
    demande: DemandeAttente,
    user_id: Annotated[int, Header(alias="X-User-Id")],
    conn: Connexion,
) -> dict:
    """Inscrit la personne en liste d'attente d'un créneau occupé."""
    if repository.trouver_salle(conn, room_id) is None:
        raise HTTPException(status_code=404, detail="Salle introuvable")
    existantes = repository.reservations_de_salle(conn, room_id)
    if services.salle_libre(existantes, demande.start_at, demande.end_at):
        raise HTTPException(status_code=409, detail="La salle est libre : réservez-la")
    debut, fin = services.en_utc(demande.start_at), services.en_utc(demande.end_at)
    inscrits = repository.inscriptions_en_attente(conn, room_id, debut, fin)
    if services.deja_inscrit(inscrits, user_id):
        raise HTTPException(status_code=409, detail="Déjà inscrit sur ce créneau")
    nouvel_id = repository.inscrire_en_attente(conn, room_id, user_id, debut, fin)
    return {"id": nouvel_id, "room_id": room_id, "start_at": debut, "end_at": fin,
            "position": len(inscrits) + 1}


@app.get("/rooms/{room_id}/waitlist", response_model=list[InscriptionAttente])
def voir_liste_d_attente(room_id: int, conn: Connexion) -> list[dict]:
    """Liste d'attente d'une salle, dans l'ordre d'arrivée, sans donnée personnelle."""
    if repository.trouver_salle(conn, room_id) is None:
        raise HTTPException(status_code=404, detail="Salle introuvable")
    lignes = repository.liste_d_attente(conn, room_id)
    return [{**ligne, "position": rang} for rang, ligne in enumerate(lignes, start=1)]
