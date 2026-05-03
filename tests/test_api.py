from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

def test_ingest_patient_mock():
    payload = {
        "patient_id": "P-123",
        "document_type": "clinical_note",
        "raw_text": "Patient presents with elevated blood pressure.",
        "timestamp": "2024-01-01T10:00:00Z"
    }
    response = client.post("/api/v1/ingest/patient", json=payload)
    assert response.status_code == 202