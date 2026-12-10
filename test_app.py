import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_aluno_3918(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.headers.get("X-Aluno-Id") == "aluno-3918"
    dados = resp.get_json()
    assert dados["status"] == "ok"
    # Falha proposital para comprovar bloqueio na pipeline de CI
    assert dados["aluno_id"] == "aluno-3918"


def test_put_item_valido_aluno_3918(client):
    resp = client.put("/itens/1", json={"nome": "Sensor-A-aluno-3918"})
    assert resp.status_code == 200
    assert resp.get_json() == {"id": "1", "nome": "Sensor-A-aluno-3918"}


def test_put_item_invalido_sem_nome(client):
    resp = client.put("/itens/2", json={"device_id": "sensor-aluno-3918"})
    assert resp.status_code == 400
    assert "erro" in resp.get_json()
