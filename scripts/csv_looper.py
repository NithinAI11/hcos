import pandas as pd
import requests

df = pd.read_csv("notes.csv") # Synthea notes
for index, row in df.head(100).iterrows(): # Ingest first 100
    payload = {
        "patient_id": row['PATIENT'],
        "document_type": "clinical_note",
        "raw_text": row['TEXT'],
        "timestamp": row['DATE']
    }
    requests.post("http://localhost:8000/api/v1/ingest/patient", json=payload)