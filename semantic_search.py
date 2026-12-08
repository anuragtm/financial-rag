import json
from pathlib import Path
from sentence_transformers import SentenceTransformer

import numpy as np

project_folder = Path(__file__).resolve().parent
processed_folder = project_folder / "data" / "processed"

chunks_path = processed_folder / "visa_2025_chunks.json"
embeddings_path = processed_folder / "visa_2025_embeddings.npy"

with chunks_path.open("r", encoding="utf-8") as file:
    chunks = json.load(file)

embeddings = np.load(embeddings_path, allow_pickle=False)

if len(chunks) != embeddings.shape[0]:
    raise ValueError("Chunk count and embedding row count do not match.")

print("Chunks loaded:", len(chunks))
print("Embeddings loaded:", embeddings.shape)

model = SentenceTransformer("BAAI/bge-small-en-v1.5", device="cpu")
question = input("Enter a question: ").strip()
if not question:
    raise ValueError("Please enter a question.")

query_instruction = "Represent this sentence for searching relevant passages: "

question_embedding = model.encode(
    query_instruction + question,
    normalize_embeddings=True,
)

print("Question:", question)
print("Question embedding shape:", question_embedding.shape)

#comparing qstion with all 304 chunk vectors

scores = embeddings @ question_embedding
print("Number of similarity scores:", len(scores))
print("First 5 scores:", scores[:5])



#next: rank scores and diplay 5 most similar chunks
top_indices = np.argsort(-scores)[:5]

print("\nTop 5 semantic search results:")

for rank, index in enumerate(top_indices, start=1):
    chunk = chunks[index]

    print(
        f"\nRank: {rank} | Chunk: {chunk['chunk_id']} "
        f"| Score: {float(scores[index]):.4f}"
    )
    print("Source:", chunk["source_file"])
    print("PDF page:", chunk["pdf_page"])
    print(chunk["text"])