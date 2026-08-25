from fastapi.testclient import TestClient
from main import app, db_tasks

client = TestClient(app)

def setup_function():
    """Mengosongkan database memori sebelum setiap tes berjalan"""
    db_tasks.clear()

def test_create_task_success():
    payload = {
        "title": "Belajar Python FastAPI",
        "description": "Bikin backend tanpa pusing error merah",
        "category": "Edukasi",
        "priority": "High",
        "deadline": "2026-12-31T23:59:59"
    }
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert data["title"] == "Belajar Python FastAPI"

def test_create_task_invalid_priority():
    # Mengetik prioritas salah (bukan Low/Medium/High) otomatis memicu error 422/400
    payload = {
        "title": "Task Gagal",
        "category": "Test",
        "priority": "Super_High",  # Salah input
        "deadline": "2026-12-31T23:59:59"
    }
    response = client.post("/tasks", json=payload)
    assert response.status_code == 422  # Unprocessable Entity (Validasi bawaan FastAPI)

def test_get_task_not_found():
    response = client.get("/tasks/id-palsu-123")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task does not exist."
