"""Fixtures communes : chaque test a sa propre base, neuve."""

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch) -> TestClient:
    """Un client HTTP branché sur une base temporaire."""
    monkeypatch.setenv("MEETROOM_DB", str(tmp_path / "test.db"))
    return TestClient(app)
