import time
import fitz
import faiss
import numpy as np
import ollama
from sentence_transformers import SentenceTransformer

PDF_PATH = "document.pdf"
MODEL_NAME = "qwen2.5:1.5b"
EMBED_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE = 700
CHUNK_OVERLAP = 100
TOP_K = 3

def load_and_chunk(pdf_path):
    doc = fitz.open(pdf_path)
    chunks = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        for i in range(0, len(text), CHUNK_SIZE - CHUNK_OVERLAP):
            piece = text[i : i + CHUNK_SIZE].strip()
            if len(piece) > 40:
                chunks.append({"page": page_num, "text": piece})
    return chunks

print("Loading PDF and building index...")
chunks = load_and_chunk(PDF_PATH)
embedder = SentenceTransformer(EMBED_MODEL)
embeddings = embedder.encode([c["text"] for c in chunks], show_progress_bar=False)
embeddings = np.array(embeddings, dtype="float32")

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)
print(f"Indexed {len(chunks)} chunks.\n")

def ask(question):
    t0 = time.time()
    q_emb = np.array(embedder.encode([question]), dtype="float32")
    _, indices = index.search(q_emb, TOP_K)

    retrieved = [chunks[i] for i in indices[0]]
    context = "\n\n".join(
        [f"[Page {r['page']}]: {r['text']}" for r in retrieved]
    )

    prompt = f"""Answer ONLY using the provided context. If the answer is not in the context, say "Not found in the document."
Always cite the page number(s) like (Page X).

Context:
{context}

Question: {question}
Answer:"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        options={"num_ctx": 2048, "temperature": 0.1},
    )
    elapsed = round(time.time() - t0, 2)
    return response["message"]["content"], retrieved, elapsed

if __name__ == "__main__":
    while True:
        q = input("\nAsk a question (or 'exit'): ").strip()
        if q.lower() == "exit":
            break
        ans, sources, sec = ask(q)
        print(f"\nAnswer ({sec}s):\n{ans}")
        print("\nSources used:")
        for s in sources:
            print(f"  - Page {s['page']}: {s['text'][:120]}...")