"""Connexion SQLite et création du schéma."""

import os
import sqlite3
from collections.abc import Iterator

SCHEMA = """
CREATE TABLE IF NOT EXISTS rooms (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    capacity INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id),
    title TEXT NOT NULL,
    start_at TEXT NOT NULL,
    end_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS waitlist (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id),
    user_id INTEGER NOT NULL,
    start_at TEXT NOT NULL,
    end_at TEXT NOT NULL
);
"""

SALLES_DE_DEPART = [("Atlas", 4), ("Bora", 8), ("Cèdre", 20)]


def chemin_base() -> str:
    """Renvoie le chemin de la base : variable MEETROOM_DB, sinon meetroom.db."""
    return os.environ.get("MEETROOM_DB", "meetroom.db")


def connecter() -> sqlite3.Connection:
    """Ouvre la base, crée les tables et ajoute les salles de départ si elle est vide."""
    conn = sqlite3.connect(chemin_base(), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    if conn.execute("SELECT COUNT(*) FROM rooms").fetchone()[0] == 0:
        conn.executemany("INSERT INTO rooms (name, capacity) VALUES (?, ?)", SALLES_DE_DEPART)
        conn.commit()
    return conn


def obtenir_connexion() -> Iterator[sqlite3.Connection]:
    """Dépendance FastAPI : une connexion par requête, fermée à la fin."""
    conn = connecter()
    try:
        yield conn
    finally:
        conn.close()
