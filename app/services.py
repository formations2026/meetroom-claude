"""Règles métier de MeetRoom : ni FastAPI, ni SQL."""

from datetime import UTC, datetime


def en_utc(moment: datetime) -> str:
    """Convertit une date avec fuseau en texte ISO 8601, en UTC."""
    return moment.astimezone(UTC).isoformat()


def chevauche(debut_a: datetime, fin_a: datetime, debut_b: datetime, fin_b: datetime) -> bool:
    """Vrai si les créneaux [debut_a, fin_a) et [debut_b, fin_b) se recouvrent.

    Les bornes de fin sont exclues : deux réunions bout à bout (10 h-11 h puis 11 h-12 h)
    ne se chevauchent pas.
    """
    return debut_a < fin_b and debut_b < fin_a


def salle_libre(existantes: list[dict], debut: datetime, fin: datetime) -> bool:
    """Vrai si aucune réservation existante ne recouvre le créneau demandé."""
    for reservation in existantes:
        debut_r = datetime.fromisoformat(reservation["start_at"])
        fin_r = datetime.fromisoformat(reservation["end_at"])
        if chevauche(debut, fin, debut_r, fin_r):
            return False
    return True


def deja_inscrit(inscrits: list[dict], user_id: int) -> bool:
    """Vrai si la personne figure déjà parmi les inscrits du créneau."""
    return any(inscrit["user_id"] == user_id for inscrit in inscrits)
