"""Modèles d'entrée et de sortie de l'API."""

from pydantic import BaseModel


class Salle(BaseModel):
    """Une salle de réunion."""

    id: int
    name: str
    capacity: int
