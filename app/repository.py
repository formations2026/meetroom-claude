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
