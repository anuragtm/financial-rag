import json
from pathlib import Path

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