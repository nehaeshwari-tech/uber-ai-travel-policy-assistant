import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CHUNKS_PATH = (
    BASE_DIR / "data" / "processed" / "policy_chunks.json"
)

VECTOR_STORE_DIR = BASE_DIR / "data" / "vector_store"

INDEX_PATH = VECTOR_STORE_DIR / "policy.index"
METADATA_PATH = VECTOR_STORE_DIR / "chunks_metadata.json"


# Embedding model
MODEL_NAME = "all-MiniLM-L6-v2"


def load_chunks():
    """Load the policy chunks generated on Day 1."""

    if not CHUNKS_PATH.exists():
        raise FileNotFoundError(
            "Policy chunks not found. "
            "Run src/ingestion.py first."
        )

    with CHUNKS_PATH.open(
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    if not chunks:
        raise ValueError("No policy chunks are available.")

    return chunks


def generate_embeddings(chunks):
    """Convert policy chunks into numerical embeddings."""

    print(f"Loading embedding model: {MODEL_NAME}")

    model = SentenceTransformer(MODEL_NAME)

    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    print("Generating policy embeddings...")

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    return embeddings.astype("float32")


def create_vector_store(embeddings):
    """Create a FAISS index using cosine similarity."""

    embedding_dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(
        embedding_dimension
    )

    index.add(embeddings)

    return index


def save_vector_store(index, chunks):
    """Save the FAISS index and corresponding chunks."""

    VECTOR_STORE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    faiss.write_index(
        index,
        str(INDEX_PATH)
    )

    with METADATA_PATH.open(
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            chunks,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"FAISS index saved: {INDEX_PATH}")

    print(
        f"Chunk metadata saved: "
        f"{METADATA_PATH}"
    )


def main():

    print("\n--- Loading Policy Chunks ---")

    chunks = load_chunks()

    print(f"Total policy chunks: {len(chunks)}")

    print("\n--- Generating Embeddings ---")

    embeddings = generate_embeddings(chunks)

    print(
        f"Embedding dimension: "
        f"{embeddings.shape[1]}"
    )

    print("\n--- Creating Vector Store ---")

    index = create_vector_store(embeddings)

    print(f"Total indexed vectors: {index.ntotal}")

    save_vector_store(index, chunks)

    print("\nVector store creation completed.")


if __name__ == "__main__":
    main()