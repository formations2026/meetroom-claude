def test_liste_les_trois_salles_de_depart(client) -> None:
    reponse = client.get("/rooms")
    assert reponse.status_code == 200
    assert [salle["name"] for salle in reponse.json()] == ["Atlas", "Bora", "Cèdre"]


def test_lit_une_salle(client) -> None:
    reponse = client.get("/rooms/2")
    assert reponse.json() == {"id": 2, "name": "Bora", "capacity": 8}


def test_salle_inconnue_404(client) -> None:
    reponse = client.get("/rooms/99")
    assert reponse.status_code == 404
