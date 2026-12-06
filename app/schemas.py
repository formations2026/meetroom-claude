"""Modèles d'entrée et de sortie de l'API."""

from pydantic import AwareDatetime, BaseModel, Field, model_validator


class Salle(BaseModel):
    """Une salle de réunion."""

    id: int
    name: str
    capacity: int


class NouvelleReservation(BaseModel):
    """Ce que le client envoie pour réserver. Les dates doivent porter un fuseau (Z ou +01:00)."""

    room_id: int
    title: str = Field(min_length=1, max_length=100)
    start_at: AwareDatetime
    end_at: AwareDatetime

    @model_validator(mode="after")
    def verifier_ordre(self) -> "NouvelleReservation":
        """Refuse un créneau qui finit avant de commencer."""
        if self.end_at <= self.start_at:
            raise ValueError("end_at doit être après start_at")
        return self


class Reservation(NouvelleReservation):
    """Une réservation enregistrée."""

    id: int
