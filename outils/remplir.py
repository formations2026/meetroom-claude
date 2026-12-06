"""Remplit meetroom.db avec quelques réservations fictives, pour les démonstrations."""

from fastapi.testclient import TestClient

from app.main import app

RESERVATIONS = [
    (1, "Point équipe", "2030-01-15T09:00:00Z", "2030-01-15T10:00:00Z"),
    (1, "Revue de code", "2030-01-15T10:00:00Z", "2030-01-15T11:00:00Z"),
    (2, "Atelier IA", "2030-01-15T13:00:00Z", "2030-01-15T15:00:00Z"),
]

client = TestClient(app)
for room_id, titre, debut, fin in RESERVATIONS:
    reponse = client.post(
        "/bookings", json={"room_id": room_id, "title": titre, "start_at": debut, "end_at": fin}
    )
    print(reponse.status_code, titre)
