// ===== File: hcos-ui/src/api/hcosClient.js =====
const API_BASE = 'http://localhost:8000/api/v1';

export const hcosApi = {
  analyzePatient: async (patientId, taskType, customQuery, history) => {
    const res = await fetch(`${API_BASE}/analyze/patient/${patientId}`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ task_type: taskType, custom_query: customQuery, history }),
    });
    if (!res.ok) throw new Error("Analysis failed");
    return res.json();
  },

  getPatients: async (search = "") => {
    const res = await fetch(`${API_BASE}/patients?search=${encodeURIComponent(search)}`);
    if (!res.ok) throw new Error("Failed to fetch patients");
    return res.json();
  },

  getPatientData: async (pid) => {
    const res = await fetch(`${API_BASE}/patient/${pid}`);
    if (!res.ok) throw new Error("Failed to fetch patient data");
    return res.json();
  },

  getPatientHistory: async (pid) => {
    const res = await fetch(`${API_BASE}/analyze/history/${pid}`);
    if (!res.ok) throw new Error("Failed to fetch patient history");
    return res.json();
  },

  // FIXED: Multi-PDF Upload mapped correctly to FastAPI List[UploadFile]
  uploadGuidelinePDFs: async (files, title) => {
    const formData = new FormData();
    for (let file of files) {
      formData.append('files', file); 
    }
    formData.append('title', title || "General Knowledge Base");

    const res = await fetch(`${API_BASE}/ingest/guideline/pdf`, { method: 'POST', body: formData });
    if (!res.ok) throw new Error(`Upload Failed: ${res.statusText}`);
    return res.json();
  },

  // FIXED: Multipart form data for CSV Drag and Drop
  uploadSyntheaCSVs: async (patientFile, conditionFile, medicationFile, limit) => {
    const formData = new FormData();
    formData.append('patients', patientFile);
    if (conditionFile) formData.append('conditions', conditionFile);
    if (medicationFile) formData.append('medications', medicationFile);
    if (limit) formData.append('max_records', limit);

    const res = await fetch(`${API_BASE}/ingest/dataset/upload`, { method: 'POST', body: formData });
    if (!res.ok) throw new Error(`Upload Failed: ${res.statusText}`);
    return res.json();
  },

  runSimulation: async (pid, v, t) => {
    const res = await fetch(`${API_BASE}/simulate/${pid}`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ variable: v, target_value: t }),
    });
    if (!res.ok) throw new Error("Simulation failed");
    return res.json();
  },

  processVoiceNER: async (text) => {
    const res = await fetch(`${API_BASE}/voice/ner`, {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text }),
    });
    return res.json();
  }
};