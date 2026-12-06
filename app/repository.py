"""Accès aux données : le seul fichier qui contient du SQL."""

import sqlite3


def lister_salles(conn: sqlite3.Connection) -> list[dict]:
    """Renvoie toutes les salles, triées par nom."""
    lignes = conn.execute("SELECT id, name, capacity FROM rooms ORDER BY name").fetchall()
    return [dict(ligne) for ligne in lignes]


def trouver_salle(conn: sqlite3.Connection, room_id: int) -> dict | None:
    """Renvoie la salle demandée, ou None si elle n'existe pas."""
    ligne = conn.execute(
        "SELECT id, name, capacity FROM rooms WHERE id = ?", (room_id,)
    ).fetchone()
    return dict(ligne) if ligne else None


def reservations_de_salle(conn: sqlite3.Connection, room_id: int) -> list[dict]:
    """Renvoie les réservations d'une salle, de la plus tôt à la plus tard."""
    lignes = conn.execute(
        "SELECT id, room_id, title, start_at, end_at FROM bookings"
        " WHERE room_id = ? ORDER BY start_at",
        (room_id,),
    ).fetchall()
    return [dict(ligne) for ligne in lignes]


def creer_reservation(
    conn: sqlite3.Connection, room_id: int, title: str, start_at: str, end_at: str
) -> int:
    """Enregistre une réservation et renvoie son identifiant."""
    curseur = conn.execute(
        "INSERT INTO bookings (room_id, title, start_at, end_at) VALUES (?, ?, ?, ?)",
        (room_id, title, start_at, end_at),
    )
    conn.commit()
    return curseur.lastrowid


def chercher_reservations(conn: sqlite3.Connection, texte: str) -> list[dict]:
    """Renvoie les réservations dont le titre contient le texte (requête paramétrée)."""
    lignes = conn.execute(
        "SELECT id, room_id, title, start_at, end_at FROM bookings"
        " WHERE title LIKE ? ORDER BY start_at",
        (f"%{texte}%",),
    ).fetchall()
    return [dict(ligne) for ligne in lignes]


def inscriptions_en_attente(
    conn: sqlite3.Connection, room_id: int, start_at: str, end_at: str
) -> list[dict]:
    """Renvoie les inscrits sur un créneau précis, dans l'ordre d'arrivée."""
    lignes = conn.execute(
        "SELECT id, room_id, user_id, start_at, end_at FROM waitlist"
        " WHERE room_id = ? AND start_at = ? AND end_at = ? ORDER BY id",
        (room_id, start_at, end_at),
    ).fetchall()
    return [dict(ligne) for ligne in lignes]


def inscrire_en_attente(
    conn: sqlite3.Connection, room_id: int, user_id: int, start_at: str, end_at: str
) -> int:
    """Ajoute une inscription en liste d'attente et renvoie son identifiant."""
    curseur = conn.execute(
        "INSERT INTO waitlist (room_id, user_id, start_at, end_at) VALUES (?, ?, ?, ?)",
        (room_id, user_id, start_at, end_at),
    )
    conn.commit()
    return curseur.lastrowid


def liste_d_attente(conn: sqlite3.Connection, room_id: int) -> list[dict]:
    """Renvoie la liste d'attente d'une salle, SANS l'identifiant des personnes."""
    lignes = conn.execute(
        "SELECT id, room_id, start_at, end_at FROM waitlist WHERE room_id = ? ORDER BY id",
        (room_id,),
    ).fetchall()
    return [dict(ligne) for ligne in lignes]
