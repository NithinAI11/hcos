import requests
import json

def test_ingestion():
    url = "http://localhost:8000/api/v1/ingest/patient"
    payload = {
        "patient_id": "PATIENT-999",
        "document_type": "lab_report",
        "raw_text": "A1C levels at 8.2%, indicative of poorly controlled diabetes. Prescribed Metformin.",
        "timestamp": "2024-03-01T12:00:00Z"
    }
    
    response = requests.post(url, json=payload)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    test_ingestion()