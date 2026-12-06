"""Tests d'attaque : ils prouvent que la recherche résiste à une injection SQL."""


def reserver(client, titre: str, debut: str, fin: str) -> None:
    client.post("/bookings", json={"room_id": 1, "title": titre,
                                   "start_at": f"2030-01-15T{debut}:00Z",
                                   "end_at": f"2030-01-15T{fin}:00Z"})


def test_la_recherche_trouve_par_titre(client) -> None:
    reserver(client, "Point équipe", "09:00", "10:00")
    reserver(client, "Revue de code", "10:00", "11:00")
    reponse = client.get("/bookings/search", params={"q": "Revue"})
    assert [r["title"] for r in reponse.json()] == ["Revue de code"]


def test_une_injection_sql_ne_renvoie_rien(client) -> None:
    reserver(client, "Point équipe", "09:00", "10:00")
    reserver(client, "Revue de code", "10:00", "11:00")
    reponse = client.get("/bookings/search", params={"q": "%' OR 1=1 --"})
    assert reponse.status_code == 200
    assert reponse.json() == []


def test_une_recherche_trop_longue_est_refusee(client) -> None:
    reponse = client.get("/bookings/search", params={"q": "x" * 51})
    assert reponse.status_code == 422
