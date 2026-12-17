"""Tests de non-régression des failles de sécurité."""
import runpy
from pathlib import Path

import flask

from app.config import Config


def test_recherche_injection_sql(client):
    client.post("/tasks", json={"title": "Tâche confidentielle"})
    resp = client.get("/tasks/search", query_string={"q": "' OR '1'='1"})
    assert resp.status_code == 200
    assert resp.get_json() == []


def test_import_yaml_dangereux_refuse(client):
    charge = '!!python/object/apply:os.system ["echo test"]'
    resp = client.post("/tasks/import", data=charge)
    assert resp.status_code == 400


def test_serveur_de_developpement(monkeypatch, tmp_path):
    options = {}
    monkeypatch.setattr(Config, "DATABASE", str(tmp_path / "dev.db"))
    monkeypatch.setattr(flask.Flask, "run", lambda self, **kwargs: options.update(kwargs))
    wsgi = Path(__file__).resolve().parents[1] / "wsgi.py"
    runpy.run_path(str(wsgi), run_name="__main__")
    assert not options.get("debug")
    assert options.get("host", "127.0.0.1") == "127.0.0.1"
