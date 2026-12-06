CRENEAU = {
    "room_id": 1,
    "title": "Point équipe",
    "start_at": "2030-01-15T10:00:00Z",
    "end_at": "2030-01-15T11:00:00Z",
}


def reserver(client, **changements):
    """Envoie une demande de réservation : le créneau de base, modifié par changements."""
    return client.post("/bookings", json={**CRENEAU, **changements})


def test_reserve_une_salle_libre(client) -> None:
    reponse = reserver(client)
    assert reponse.status_code == 201
    assert reponse.json()["id"] == 1


def test_refuse_un_chevauchement(client) -> None:
    reserver(client)
    reponse = reserver(client, start_at="2030-01-15T10:30:00Z", end_at="2030-01-15T11:30:00Z")
    assert reponse.status_code == 409


def test_accepte_deux_reunions_bout_a_bout(client) -> None:
    reserver(client)
    reponse = reserver(client, start_at="2030-01-15T11:00:00Z", end_at="2030-01-15T12:00:00Z")
    assert reponse.status_code == 201


def test_refuse_une_fin_avant_le_debut(client) -> None:
    reponse = reserver(client, end_at="2030-01-15T09:00:00Z")
    assert reponse.status_code == 422


def test_reservation_salle_inconnue_404(client) -> None:
    reponse = reserver(client, room_id=99)
    assert reponse.status_code == 404


def test_liste_les_reservations_de_la_salle(client) -> None:
    reserver(client, title="Point équipe")
    reserver(client, title="Revue de code", start_at="2030-01-15T11:00:00Z",
             end_at="2030-01-15T12:00:00Z")
    reponse = client.get("/rooms/1/bookings")
    assert [r["title"] for r in reponse.json()] == ["Point équipe", "Revue de code"]
