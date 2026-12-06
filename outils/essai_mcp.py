"""Parle au serveur MCP comme le fait Claude Code : le lancer, lister ses outils, les appeler."""

import asyncio
import json
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main() -> None:
    serveur = StdioServerParameters(command=sys.executable, args=["outils/mcp_meetroom.py"])
    async with stdio_client(serveur) as (lecture, ecriture):
        async with ClientSession(lecture, ecriture) as session:
            await session.initialize()
            outils = await session.list_tools()
            print("outils :", ", ".join(outil.name for outil in outils.tools))
            salles = await session.call_tool("lister_salles", {})
            print("lister_salles ->")
            for bloc in salles.content:
                print("  ", json.dumps(json.loads(bloc.text), ensure_ascii=False))
            jour = await session.call_tool("reservations_du_jour", {"jour": "2030-01-15"})
            print("reservations_du_jour(2030-01-15) ->")
            for bloc in jour.content:
                r = json.loads(bloc.text)
                heures = f"{r['start_at'][11:16]}-{r['end_at'][11:16]}"
                print(f"   {heures}  {r['salle']:<6} {r['title']}")


asyncio.run(main())
