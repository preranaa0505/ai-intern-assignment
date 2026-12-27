# 1-Page Assignment Summary Note

## Overview
Built and evaluated a fully local RAG Q&A system over a 54-page academic syllabus PDF (`AIDS-R2026-Syllbus-Book.pdf`), benchmarked it on 25 questions across difficulty tiers (10 easy, 10 hard, 5 unanswerable), and scored 25 Indian private/deemed universities for an on-device AI-enabled campus deployment.

## Key Results (Part B)
| Metric | Baseline (`TOP_K=3`) | Experiment (`TOP_K=5`) |
| --- | --- | --- |
| Indexed Chunks | 203 | 203 |
| Avg Latency (s) | 374.18 (6.97 excl. Q6/Q7 sleep outliers) | 10.16 (min 3.48s, median 9.49s, max 18.95s) |
| Accuracy (out of 25) | 16/25 (64.0%) | 16/25 (64.0%) |
| Hallucination Rate | 7/25 (28.0%) | 8/25 (32.0%) |
| Refusal Accuracy (Unanswerable Q21–Q25) | 5/5 (100%) | 5/5 (100%) |
| Peak Python RAM (MB) | 297.0 | *(note from console/Task Manager)* |

**Key Takeaway:** Increasing `TOP_K` from 3 to 5 fixed Q14 (*Standards in AI&DS* -> V Semester), but introduced noise on Q10 (*Project Work II* wrongly paired with VII Semester), leaving overall accuracy unchanged at 64.0% while increasing median latency by ~3 seconds.

## 3 Worst Failures & Concrete Fixes
1. **Q2 (Wrong Institution):** Cited a textbook publisher (*Cambridge University Press, 2015*) instead of Bannari Amman Institute of Technology. **Fix:** Add metadata/header boosting for page 1 and cover-level keywords (`institution`, `syllabus`, `regulations`).
2. **Q9 & Q12 (Table Column Confusion):** Flipped CA/ES mark splits (40/60 vs 60/40) and treated sub-scores as total marks (100) because flat text extraction broke table columns. **Fix:** Use table-aware PDF extraction (`pdfplumber`) outputting Markdown tables so column headers stay bound to each value.
3. **Q13 (Missed NPTEL Code) & Q20 (Course Cross-Contamination):** Mixed syllabus details between `26HS001` and `26HS004` and missed exact code `26MA101`. **Fix:** Chunk strictly by course-code boundaries and add hybrid keyword (BM25) + FAISS retrieval.

## Tools & Environment
- **Hardware:** Lenovo IdeaPad 3 (Intel i3-1115G4, ~8 GB usable RAM, Windows)
- **Local Stack:** Python, Ollama (`qwen2.5:1.5b`), `all-MiniLM-L6-v2`, FAISS, PyMuPDF (`fitz`), `psutil`
- **AI Assistance:** Used for debugging Ollama pull/IPv6 issues, drafting Python scripts (`app.py`, `eval.py`), grading verification, and creating the 25-university CSV template.

## Time Spent
- Setup & Ollama troubleshooting: ~*(X)* hours
- Part A (`app.py` + PDF test): ~*(X)* hours
- Part B (25-question benchmark, runs, scoring): ~*(X)* hours
- Part C (`universities_25.csv` + Top 5 notes): ~*(X)* hours
- Documentation & videos: ~*(X)* hours

## What I Would Build in Week 1
1. **Better Table & Layout Parsing:** Switch from plain text extraction to table-aware parsing (`pdfplumber` / structured markdown) so credit/mark splits and semester totals stay intact.
2. **Header-Aware Chunking & Hybrid Search:** Chunk by course code/section headers and combine FAISS vector search with BM25 keyword matching for exact codes like `26MA101` or `26GE006`.
3. **Strict Citation Verification:** Add a post-check verifying that every cited `(Page X)` contains the key numbers/terms in the answer, flagging or refusing unsupported claims.
