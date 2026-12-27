import csv
import time
import psutil
import app

RUN_TAG = "experiment_topk5"  # change to "experiment_topk5" for the second run
app.TOP_K = 5         # change to 5 for your one-change experiment

process = psutil.Process()
peak_ram_mb = 0.0
rows = []

with open("questions.csv", newline="", encoding="utf-8") as f:
    questions = list(csv.DictReader(f))

for q in questions:
    t0 = time.time()
    ans, sources, _ = app.ask(q["question"])
    elapsed = round(time.time() - t0, 2)

    ram_mb = process.memory_info().rss / (1024 * 1024)
    peak_ram_mb = max(peak_ram_mb, ram_mb)

    pages = sorted({s["page"] for s in sources})
    print(f"[{q['id']}] ({q['difficulty']}) {elapsed}s -> pages {pages}")

    rows.append({
        "id": q["id"],
        "difficulty": q["difficulty"],
        "question": q["question"],
        "expected": q["expected"],
        "answer": ans.replace("\n", " ").strip(),
        "pages_retrieved": ",".join(map(str, pages)),
        "latency_sec": elapsed,
        "correct_0_1": "",        # fill 1 (right) or 0 (wrong)
        "hallucinated_yes_no": "",# fill yes or no
    })

out_file = f"results_{RUN_TAG}.csv"
with open(out_file, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

avg_lat = round(sum(r["latency_sec"] for r in rows) / len(rows), 2)
print(f"\nSaved {out_file} | Avg latency: {avg_lat}s | Python RSS peak: {round(peak_ram_mb, 1)} MB")
print("Tip: also note Ollama's peak RAM in Task Manager during the run.")
