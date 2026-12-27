# Local RAG Syllabus Q&A (AI & Data Science Intern Assignment)

A lightweight, **100% local Retrieval-Augmented Generation (RAG)** Q&A pipeline built to run on low-spec hardware (Lenovo IdeaPad 3, Intel i3-1115G4, ~8 GB usable RAM) with mandatory page citations.

## Tech Stack
- **LLM:** Ollama (`qwen2.5:1.5b`)
- **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)
- **Vector Store:** FAISS (`IndexFlatL2`)
- **PDF Parsing:** PyMuPDF (`fitz`)
- **Evaluation & Tracking:** Python `csv`, `psutil`

## Project Structure
- `document.pdf` — Source document (Bannari Amman Institute of Technology B.Tech. AI&DS 2026 Regulations, Curriculum & Syllabi, 54 pages)
- `app.py` — Local RAG indexing and Q&A script with page citations
- `questions.csv` — 25-question benchmark (10 easy, 10 hard, 5 unanswerable)
- `eval.py` — Automated benchmark runner logging answers, retrieved pages, latency, and peak Python RAM
- `results_baseline.csv` — Baseline run (`TOP_K=3`, `CHUNK_SIZE=700`, `CHUNK_OVERLAP=100`)
- `results_experiment_topk5.csv` — Experiment run (`TOP_K=5`)
- `universities_25_filled.csv` — Scoring matrix of 25 Indian private/deemed universities for an AI-enabled campus

## Setup (< 10 Minutes)

1. **Install Ollama & pull the model:**
   Download Ollama for Windows, then run:
   ```cmd
   ollama pull qwen2.5:1.5b
