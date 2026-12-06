"""Serveur MCP « meetroom » : un accès en LECTURE SEULE à la base, pour l'agent.

L'agent peut lister les salles et les réservations d'un jour. Il ne peut rien écrire :
la base est ouverte en mode « ro » (read only).
"""

import logging
import sqlite3
from contextlib import closing
from pathlib import Path

from mcp.server import MCPServer

logging.basicConfig(level=logging.INFO)  # les journaux vont sur stderr : jamais de print()
BASE = Path(__file__).resolve().parent.parent / "meetroom.db"

mcp = MCPServer("meetroom")


def _lire(requete: str, parametres: tuple = ()) -> list[dict]:
    """Exécute une requête de lecture sur la base, ouverte en lecture seule."""
    with closing(sqlite3.connect(f"file:{BASE.as_posix()}?mode=ro", uri=True)) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(ligne) for ligne in conn.execute(requete, parametres).fetchall()]


@mcp.tool()
def lister_salles() -> list[dict]:
    """Liste les salles de réunion : identifiant, nom, capacité."""
    return _lire("SELECT id, name, capacity FROM rooms ORDER BY name")


@mcp.tool()
def reservations_du_jour(jour: str) -> list[dict]:
    """Réservations d'un jour (AAAA-MM-JJ), toutes salles, triées par heure de début."""
    return _lire(
        "SELECT b.id, r.name AS salle, b.title, b.start_at, b.end_at"
        " FROM bookings b JOIN rooms r ON r.id = b.room_id"
        " WHERE substr(b.start_at, 1, 10) = ? ORDER BY b.start_at",
        (jour,),
    )


if __name__ == "__main__":
    mcp.run()  # transport stdio par défaut
