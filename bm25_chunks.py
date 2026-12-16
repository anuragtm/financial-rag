import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi


def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())


project_folder = Path(__file__).resolve().parent
chunks_path = project_folder / "data" / "processed" / "visa_2025_chunks.json"
with chunks_path.open("r", encoding="utf-8") as file:
    chunks = json.load(file)

tokenized_chunks = [tokenize(chunk["text"]) for chunk in chunks]
bm25 = BM25Okapi(tokenized_chunks)

question = input("Enter a question: ").strip()
scores = bm25.get_scores(tokenize(question))

top_indices = sorted(
    range(len(chunks)),
    key=lambda index: -scores[index],
)[:5]

for rank, index in enumerate(top_indices, start=1):
    chunk = chunks[index]
    print(
        f"\nRank: {rank} | Chunk: {chunk['chunk_id']} "
        f"| PDF page: {chunk['pdf_page']} | Score: {scores[index]:.4f}"
    )
    print(chunk["text"])