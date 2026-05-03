<div align="center">

<br/>

```
██╗  ██╗ ██████╗ ██████╗ ███████╗
██║  ██║██╔════╝██╔═══██╗██╔════╝
███████║██║     ██║   ██║███████╗
██╔══██║██║     ██║   ██║╚════██║
██║  ██║╚██████╗╚██████╔╝███████║
╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝
```

# Healthcare Cognitive Operating System

### *A cognitive intelligence layer for clinical medicine — not another EHR.*

<br/>

[![Status](https://img.shields.io/badge/Status-Early%20Prototype-orange?style=for-the-badge)](https://github.com/NithinAI11)
[![Architecture](https://img.shields.io/badge/Architecture-Multi--Agent%20LangGraph-blueviolet?style=for-the-badge)](https://github.com/NithinAI11)
[![LLM](https://img.shields.io/badge/LLM-Groq%20·%20Llama%203.3--70B-00C7B7?style=for-the-badge)](https://groq.com)
[![RAG](https://img.shields.io/badge/RAG-Hybrid%20+%20Cross--Encoder-crimson?style=for-the-badge)](https://github.com/NithinAI11)
[![Stack](https://img.shields.io/badge/Stack-FastAPI%20·%20React%20·%20Qdrant-4A90D9?style=for-the-badge)](https://github.com/NithinAI11)
[![Built by](https://img.shields.io/badge/Built%20by-Nithin%20·%20AI%20Engineer-222?style=for-the-badge&logo=github)](https://github.com/NithinAI11)

<br/>

> ⚠️ **Early-stage research prototype** — not a finished product, not FDA-cleared, and not intended for clinical deployment in its current form. This is an architectural exploration of how multi-agent AI, hybrid RAG, and deterministic safety guardrails can be combined to build the *next generation* of clinical intelligence tooling. Production hardening, compliance, and clinical validation are future milestones.

<br/>

</div>

---

## 🎬 See It In Action

> Click the thumbnail to watch the full end-to-end demo on YouTube

<div align="center">

[![HCOS Full System Demo](https://img.youtube.com/vi/Wc5NmjrSvtg/maxresdefault.jpg)](https://youtu.be/Wc5NmjrSvtg)

*Full walkthrough — data ingestion → MDT swarm → citation-grounded clinical dossier → live telemetry*

</div>

---

## Why This Exists

Electronic Health Records like Epic and Cerner were built in the 1990s — for **billing and compliance**, not clinical thinking. When a physician opens a patient chart today, they manually read across dozens of disconnected tabs — Labs, Notes, Meds, History — and form a clinical picture entirely inside their own head.

In a 15-minute consultation with a 40-page chart, critical contraindications get missed. Physicians spend **2 hours documenting for every 1 hour of patient care** — a crisis known in medicine as "Pajama Time."

**HCOS is not an EHR replacement.** It's a **Cognitive Layer** that sits *above* existing systems — synthesizing structured EMR facts and unstructured clinical guidelines through a multi-agent AI deliberation engine, and producing auditable, citation-grounded clinical intelligence in seconds.

---

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        HCOS — High-Level Architecture                       │
│                                                                             │
│   ┌────────────────────────────────────────────────────────────────────┐   │
│   │   React + Vite  (Client Layer)                                     │   │
│   │   Dashboard · Dossier View · Voice Copilot · SVG Body Map          │   │
│   │   WebSocket Live Feed · What-If Simulator · Anatomical Mapping     │   │
│   └───────────────────────────┬────────────────────────────────────────┘   │
│                               │  REST + WebSocket                           │
│   ┌───────────────────────────▼────────────────────────────────────────┐   │
│   │              FastAPI  Async Gateway                                 │   │
│   │   /analyze/patient   /ingest   /ws/mdt   /voice/ner                │   │
│   └──────┬──────────────────────┬──────────────────────┬───────────────┘   │
│           │                     │                      │                    │
│   ┌───────▼──────┐   ┌──────────▼───────┐   ┌─────────▼──────────────┐    │
│   │ PostgreSQL / │   │  Qdrant Vector DB │   │  LangGraph MDT Swarm   │    │
│   │ SQLite       │   │  384D vectors     │   │  5-Node StateGraph      │    │
│   │ (Asyncpg)    │   │  Metadata-        │   │  Adversarial Agents     │    │
│   │              │   │  filtered         │   │                         │    │
│   │ EMR Facts:   │   │  (HIPAA by        │   │  Dr. Osler  (Chief)     │    │
│   │ demographics │   │   design)         │   │  → Cardiologist         │    │
│   │ vitals, meds │   │                   │   │  → PharmD               │    │
│   │ conditions   │   │  Clinical PDFs,   │   │  → Osler Revise         │    │
│   └──────────────┘   │  AHA/ADA Guides,  │   │  → CMO Compile          │    │
│                      │  Medical Lit.     │   └─────────────────────────┘    │
│                      └───────────────────┘                                  │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## The Five Core Pillars

### ❶ &nbsp; LangGraph MDT Swarm — Multi-Agent Clinical Deliberation

Single-shot LLM prompts ("summarize this patient") are hallucination factories. HCOS replaces them with a **deterministic StateGraph** that replicates the structure of a real hospital Multi-Disciplinary Team. Five AI agents deliberate adversarially over every patient case:

```
PatientState { SQL Facts + [REF-X] Tagged Vector Context }
         │
         ▼
┌─────────────────────────────────────────┐
│  Dr. Osler — Chief Attending            │
│  Drafts a structured 5-point clinical   │
│  assessment using only verified facts   │
│  and retrieved guideline references     │
└──────────────────┬──────────────────────┘
                   │
        ┌──────────┴──────────┐
        ▼                     ▼
┌──────────────────┐  ┌───────────────────────┐
│  Dr. Heart       │  │  PharmD               │
│  Cardiologist    │  │  Clinical Pharmacist  │
│  Systemic risk   │  │  Drug-drug interaction│
│  review          │  │  sweep on every med   │
└──────┬───────────┘  └───────────┬───────────┘
       │                          │
       └──────────┬───────────────┘
                  ▼
┌─────────────────────────────────────────┐
│  Dr. Osler — Revise                     │
│  Rewrites the draft incorporating all   │
│  specialist safety critiques            │
└──────────────────┬──────────────────────┘
                   ▼
┌─────────────────────────────────────────┐
│  CMO Compile                            │
│  Extracts strict JSON findings          │
│  separately from Markdown — prevents    │
│  JSON escape crashes on long text       │
└──────────────────┬──────────────────────┘
                   ▼
   HCOSResponse { Markdown + JSON Findings + Source Array }
```

Each node is an adversarial check on the one before it. The PharmD agent never skips a contraindication because it's tired. The architecture emulates a hospital tumor board — in seconds.

---

### ❷ &nbsp; Hybrid RAG + Cross-Encoder Reranking

Vector similarity alone is clinically unsafe. Returning semantically-close-but-wrong chunks for a drug dosage query is a patient safety failure. HCOS runs a **two-stage retrieval pipeline:**

```
Clinical Query
      │
      ▼
Stage 1 — Dense Vector Search  (all-MiniLM-L6-v2)
      Qdrant fetches Top 30 candidate chunks
      Metadata-filtered by patient_id or GLOBAL_GUIDELINE scope
      → Cross-patient contamination blocked at query level (HIPAA)
      │
      ▼
Stage 2 — Cross-Encoder Reranking  (ms-marco-MiniLM-L-6-v2)
      Query + each candidate → concatenated → classification head
      Outputs absolute relevance scores (not vector distance estimates)
      Trims 30 → Top 5 clinically relevant chunks
      │
      ▼
Python labels chunks [REF-1] … [REF-5]
Injected into PatientState for the MDT Swarm
```

Stage 1 understands **meaning.** Stage 2 understands **clinical relevance.** Both are required.

---

### ❸ &nbsp; Deterministic Anti-Hallucination Engine

The most dangerous failure mode in medical AI: a **hallucinated citation** — the LLM confidently writing `[Source: AHA Guidelines 2024, Page 3]` for a claim it invented.

HCOS eliminates this with a two-layer guardrail across backend and frontend:

**Backend — Python owns the labels, not the LLM:**
- Retrieved Qdrant chunks are labeled `[REF-1]`, `[REF-2]` by Python code — never by the model
- LLM is explicitly forbidden from inventing source names or page numbers
- LLM may only reference the exact pre-labeled tags

**Frontend — DOM-level citation verification (DossierView.jsx):**

```
Markdown arrives from backend
         │
         ▼
Regex scans for every [REF-X] occurrence
         │
         ├── (X − 1) index exists in data.sources[] ?
         │        ├── YES → Render as clickable superscript [X]
         │        └── NO  → Silently delete from the HTML DOM
         │                  (LLM hallucinated [REF-9], only 5 sources exist → erased)
         ▼
Physician clicks [1]
         │
         └── UI looks up data.sources[0] directly
             Shows raw, unmodified text from the original PDF
             Zero AI involvement. 100% auditable provenance.
```

Every claim a physician reads is traceable to its exact source passage. Hospital legal and compliance teams can verify this mechanically, on demand.

---

### ❹ &nbsp; Async Architecture + Idempotent MD5 Ingestion

Processing a 300-page clinical guideline PDF is CPU-heavy. Doing it on the main thread blocks every incoming API request. HCOS solves this with `BackgroundTasks` + `asyncio.to_thread()` and a hidden MD5 caching mechanism:

```
PDF Upload → FastAPI returns 202 Accepted instantly
         │
         └── BackgroundTasks + asyncio.to_thread()
                   │
                   ▼
         MD5 Hash generated from binary content
                   │
                   ├── Hash in SQL DocumentHash table?
                   │        └── YES → Abort silently (idempotent skip)
                   │
                   └── NO → Threadpool executes:
                              PyPDF2 text extraction
                              Sliding window chunking (300w / 50w overlap)
                              SentenceTransformer → 384D vectors
                              Upsert into Qdrant
                              Save MD5 hash to SQL
```

Hospital admins can drop entire document libraries into the ingestion panel. Already-processed files skip in milliseconds. Zero duplicate vector bloat.

---

### ❺ &nbsp; Multi-Model Fallback Cascade

LLM APIs fail. Rate limits happen. HCOS implements a **resilient cascade with exponential backoff via Tenacity:**

```
Query arrives
      │
      ▼  Try: llama-3.3-70b-versatile  (Groq)   ← Most capable
      │  Fails?
      ▼  Try: llama-3.1-8b-instant     (Groq)   ← Faster fallback
      │  Fails?
      ▼  Try: mixtral-8x7b-32768       (Groq)   ← Secondary fallback
      │  Groq network down?
      ▼  Try: Gemma2:9b                (Ollama) ← Local air-gapped fallback
```

A physician relying on HCOS during an active encounter will never see a service unavailable screen. The system **degrades its model size — never its availability.**

---

## Additional Features

| Feature | What It Does |
|---|---|
| 🎤 **Ambient Voice Copilot** | Browser-native Web Speech API dictation with real-time NER — symptoms highlighted red, medications blue, as the physician speaks |
| ⚡ **WebSocket Live Telemetry** | As LangGraph moves node-to-node, live agent status streams to `MDTLiveFeed.jsx` — physicians watch the AI deliberate in real time instead of staring at a spinner |
| 📊 **What-If Predictive Simulator** | Adjust a clinical target slider (e.g., A1C goal), see a simulated patient trajectory rendered via Recharts — gives patients visual evidence for adherence |
| 🫀 **Anatomical SVG Mapping** | Active conditions mapped onto a 2D body model — healthy organs pulse green, pathological areas trigger a glowing red ripple — full systemic picture in ~400ms |
| 🔄 **Async Throughout** | FastAPI + asyncio + SQLAlchemy 2.0 async sessions — non-blocking from ingestion to inference |

---

## Full Data Lifecycle

```
① Raw Files (Synthea CSVs + Clinical PDFs)
               │
               ▼
② Async Ingestion → SQL (structured EMR facts) + Qdrant (384D vectors)
               │
               ▼
③ Physician Query → Orchestrator → Hybrid RAG (Dense + Cross-Encoder reranking)
               │
               ▼
④ Facts + [REF-X] Context → LangGraph MDT Swarm → Critiqued & revised Markdown
               │
               ▼
⑤ CMO JSON Extraction → Python-injected final payload (zero LLM JSON-escape risk)
               │
               ▼
⑥ Payload → React Regex Parser → Mathematically verified clinical dossier
```

---

## Technology Stack

| Layer | Technology | Why |
|---|---|---|
| API Gateway | FastAPI (asyncio) | Non-blocking IO for concurrent clinical requests |
| Relational DB | PostgreSQL / SQLite + SQLAlchemy 2.0 async | Deterministic structured EMR facts |
| Vector DB | Qdrant Enterprise | Metadata filtering prevents cross-patient data leakage |
| Embeddings | `all-MiniLM-L6-v2` | 384D dense vectors — fast and accurate on clinical text |
| Reranker | `ms-marco-MiniLM-L-6-v2` | Cross-encoder absolute relevance scoring |
| Orchestration | LangGraph StateGraph | Deterministic auditable multi-agent state machine |
| LLM Inference | Groq (Llama 3.3-70B) + Ollama (Gemma2) | LPU speed + local air-gapped fallback |
| Frontend | React + Vite | Reactive component-level clinical UI |
| Visualization | Recharts | SVG-based real-time clinical data charting |
| Voice | Web Speech API | Native browser dictation, no third-party dependency |
| Real-time | WebSocket (asyncio.Queue) | Live agent thought-stream to the UI |

---

## Who This Is For

**Physicians** — Eliminate manual chart review. Walk in, glance at the anatomical SVG, read the executive summary, understand the patient in under 30 seconds.

**Patients** — The PharmD agent never gets tired and never skips a contraindication. The What-If Simulator gives patients a visual reason to stay adherent.

**Hospital Administrators & IT** — Light infrastructure. Groq LPU + stateless async FastAPI = no million-dollar GPU clusters. Qdrant metadata filtering = HIPAA compliance at the query layer by design.

**AI/ML Researchers** — The MDT Swarm pattern, two-layer anti-hallucination engine, and hybrid RAG pipeline are novel architectural patterns worth studying and extending.

**Recruiters & Hiring Teams** — This system was designed and built independently, demonstrating end-to-end ownership of multi-agent orchestration, async distributed backends, production RAG pipelines, and full-stack clinical UI.

---

## Current State & Roadmap

> ⚠️ **Prototype v0.1** — functional architecture, not production-ready. An honest early-stage system built to explore and validate architectural patterns.

**Working today:**
- [x] Full LangGraph 5-agent MDT Swarm
- [x] Hybrid RAG with Cross-Encoder reranking
- [x] Backend + frontend two-layer anti-hallucination guardrails
- [x] WebSocket live agent telemetry
- [x] MD5 idempotent async ingestion pipeline
- [x] Multi-model fallback cascade (Groq → Ollama)
- [x] Ambient Voice Copilot + real-time NER highlighting
- [x] What-If Predictive Simulator
- [x] Anatomical SVG condition mapping

**Planned milestones:**
- [ ] Production HIPAA compliance layer + full audit logging
- [ ] Epic FHIR API adapter (real EHR integration)
- [ ] Revenue Cycle Management (RCM) agent
- [ ] Longitudinal patient memory across encounters
- [ ] Real Spacy / Med-BERT NER (replacing regex NER simulator)
- [ ] Clinical validation study design
- [ ] FDA SaMD pathway research

---

## Run It Locally

```bash
# 1. Clone
git clone https://github.com/NithinAI11/hcos.git
cd hcos

# 2. Backend
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Environment
cp .env.example .env
# Add your GROQ_API_KEY to .env

# 4. Start Qdrant (Docker)
docker run -p 6333:6333 qdrant/qdrant

# 5. Launch FastAPI
uvicorn main:app --reload --port 8000

# 6. Frontend (new terminal)
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` — HCOS is live.

---

## About the Builder

Built by **[Nithin](https://github.com/NithinAI11)** — AI/Automation & GenAI Systems Engineer, aspiring AI Architect.

I build end-to-end AI systems: multi-agent orchestration, RAG pipelines, agentic automation, and production GenAI backends. HCOS is one of several architectural explorations I've built to push the boundaries of what's possible with LLMs in high-stakes domains.

**Other projects worth checking out:**
- 🔷 [PromptVertex](https://github.com/NithinAI11/prompt-vertex) — Prompt engineering & optimization framework
- 🔷 [AI Cortex](https://github.com/NithinAI11/AI-Cortex-V1) — GenAI RAG-system
- 🔷 [NSD Engine](https://github.com/NithinAI11/neural-system-decompiler) — Neural System Decompiler (graph-theory-first, cyberpunk UI)

📬 Open to senior GenAI / AI Architect roles — [github.com/NithinAI11](https://github.com/NithinAI11)

---

## Contributing

Early-stage and actively evolving. If you're an AI/ML engineer, clinical informaticist, or healthcare researcher interested in contributing — open an issue describing what you'd like to tackle.

Most open areas:
- FHIR adapter for Epic/Cerner integration
- Extended agent specializations (Radiologist, Nephrologist, Oncologist)
- Production HIPAA compliance patterns
- Clinical NER with Spacy / Med-BERT

---

## License

MIT — see [`LICENSE`](./LICENSE)

---

<div align="center">

<br/>

*Built with obsessive attention to clinical safety and system architecture.*

**If this gave you ideas — drop a ⭐ · If you want to extend it — fork it**

<br/>

[![GitHub stars](https://img.shields.io/github/stars/NithinAI11/hcos?style=social)](https://github.com/NithinAI11/hcos)
[![GitHub forks](https://img.shields.io/github/forks/NithinAI11/hcos?style=social)](https://github.com/NithinAI11/hcos/fork)
[![Follow NithinAI11](https://img.shields.io/github/followers/NithinAI11?style=social)](https://github.com/NithinAI11)

<br/>

</div>