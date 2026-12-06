import pytest

EXISTANT = {
    "room_id": 1,
    "title": "Point équipe",
    "start_at": "2030-01-15T10:00:00Z",
    "end_at": "2030-01-15T11:00:00Z",
}


@pytest.mark.parametrize(
    ("debut", "fin", "salle", "attendu"),
    [
        ("11:00", "12:00", 1, 201),  # bout à bout
        ("09:00", "10:00", 1, 201),  # bout à bout, avant
        ("10:30", "11:30", 1, 409),  # chevauchement partiel
        ("10:15", "10:45", 1, 409),  # inclus dans l'existant
        ("09:00", "12:00", 1, 409),  # englobe l'existant
        ("10:00", "11:00", 1, 409),  # identique
        ("10:00", "11:00", 2, 201),  # même heure, autre salle
    ],
)
def test_cas_limites_d_un_creneau(client, debut, fin, salle, attendu) -> None:
    client.post("/bookings", json=EXISTANT)
    reponse = client.post("/bookings", json={
        "room_id": salle,
        "title": "Nouvelle réunion",
        "start_at": f"2030-01-15T{debut}:00Z",
        "end_at": f"2030-01-15T{fin}:00Z",
    })
    assert reponse.status_code == attendu


def test_un_fuseau_horaire_est_converti_en_utc(client) -> None:
    client.post("/bookings", json=EXISTANT)
    # 11 h 30 à Paris en hiver = 10 h 30 UTC : chevauche 10 h-11 h UTC
    reponse = client.post("/bookings", json={
        **EXISTANT,
        "start_at": "2030-01-15T11:30:00+01:00",
        "end_at": "2030-01-15T12:30:00+01:00",
    })
    assert reponse.status_code == 409
