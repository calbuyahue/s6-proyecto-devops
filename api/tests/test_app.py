
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from app import app

def test_health():
    cliente = app.test_client()
    respuesta = cliente.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json["estado"] == "ok"

def test_documentos():
    cliente = app.test_client()
    respuesta = cliente.get("/api/documentos")

    assert respuesta.status_code == 200
    assert len(respuesta.json) == 4
    assert respuesta.json[0]["nombre"] == "Manual de procedimientos"
