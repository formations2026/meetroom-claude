"""Point d'entrée de l'API MeetRoom."""

from fastapi import FastAPI

app = FastAPI(title="MeetRoom")


@app.get("/health")
def health() -> dict[str, str]:
    """Indique que l'API répond."""
    return {"status": "ok"}
