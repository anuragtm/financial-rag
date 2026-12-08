## Now embed_chunks.py applies what we learned to our 304 actual report chunks, instead of handwritten example sentences in inspect_embed...
from sentence_transformers import SentenceTransformer
import json
from pathlib import Path
import numpy as np

project_folder = Path(__file__).resolve().parent
chunks_path = project_folder / "data" / "processed" / "visa_2025_chunks.json" #chunkpath to point to the saved JSOn file

with chunks_path.open("r", encoding="utf-8") as file:
    chunks = json.load(file) #load 304 complete chunk records

texts = [chunk["text"] for chunk in chunks]
## here texts means go through every chunk, take its text, and collect those texts into a list.

print("Chunks loaded:", len(chunks))
print("Texts ready for embedding:", len(texts))    


# now imma load BGE and generate an embedding for each chunk's text

model = SentenceTransformer("BAAI/bge-small-en-v1.5", device = "cpu")

embeddings = model.encode(
    texts,
    batch_size = 16,
    normalize_embeddings = True,
    show_progress_bar = True,
)
###Generates one embedding per text. The filenames and page numbers stay in chunks so we can connect search results back to their sources.
print("Embeddings shape:", embeddings.shape)

#saving embeddings to a file so our search script can load them later

embeddings_path = chunks_path.parent / "visa_2025_embeddings.npy"

np.save(embeddings_path, embeddings)

print("Embeddings saved to:", embeddings_path)