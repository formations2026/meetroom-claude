OCCUPE = {"start_at": "2030-01-15T10:00:00Z", "end_at": "2030-01-15T11:00:00Z"}


def occuper_la_salle(client) -> None:
    client.post("/bookings", json={"room_id": 1, "title": "Point équipe", **OCCUPE})


def s_inscrire(client, user_id: int, room_id: int = 1, creneau: dict = OCCUPE):
    return client.post(f"/rooms/{room_id}/waitlist", json=creneau,
                       headers={"X-User-Id": str(user_id)})


def test_s_inscrire_sur_un_creneau_occupe(client) -> None:
    occuper_la_salle(client)
    reponse = s_inscrire(client, user_id=7)
    assert reponse.status_code == 201
    assert reponse.json()["position"] == 1


def test_le_deuxieme_inscrit_est_en_position_2(client) -> None:
    occuper_la_salle(client)
    s_inscrire(client, user_id=7)
    assert s_inscrire(client, user_id=8).json()["position"] == 2


def test_liste_d_attente_salle_inconnue_404(client) -> None:
    assert s_inscrire(client, user_id=7, room_id=99).status_code == 404


def test_refuse_si_la_salle_est_libre(client) -> None:
    assert s_inscrire(client, user_id=7).status_code == 409


def test_refuse_une_double_inscription(client) -> None:
    occuper_la_salle(client)
    s_inscrire(client, user_id=7)
    assert s_inscrire(client, user_id=7).status_code == 409


def test_la_liste_ne_montre_aucun_identifiant_de_personne(client) -> None:
    occuper_la_salle(client)
    s_inscrire(client, user_id=7)
    s_inscrire(client, user_id=8)
    reponse = client.get("/rooms/1/waitlist")
    assert [i["position"] for i in reponse.json()] == [1, 2]
    assert all("user_id" not in inscription for inscription in reponse.json())
