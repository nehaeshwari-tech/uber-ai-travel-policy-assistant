import json

import faiss
from sentence_transformers import SentenceTransformer

from src.embeddings import (
    MODEL_NAME,
    INDEX_PATH,
    METADATA_PATH
)


class PolicyRetriever:

    def __init__(self):
        """Load the embedding model and FAISS index."""

        if not INDEX_PATH.exists():
            raise FileNotFoundError(
                "FAISS index not found. "
                "Run src/embeddings.py first."
            )

        if not METADATA_PATH.exists():
            raise FileNotFoundError(
                "Chunk metadata not found."
            )

        self.model = SentenceTransformer(
            MODEL_NAME
        )

        self.index = faiss.read_index(
            str(INDEX_PATH)
        )

        with METADATA_PATH.open(
            "r",
            encoding="utf-8"
        ) as file:

            self.chunks = json.load(file)

        if self.index.ntotal != len(self.chunks):
            raise ValueError(
                "Vector index and chunk metadata "
                "do not match."
            )


    def search_policy(self, query, top_k=3):
        """Retrieve the most relevant policy chunks."""

        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query cannot be empty.")

        if not isinstance(top_k, int) or top_k < 1:
            raise ValueError("top_k must be positive.")

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        ).astype("float32")

        top_k = min(
            top_k,
            self.index.ntotal
        )

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, index in zip(
            scores[0],
            indices[0]
        ):

            if index == -1:
                continue

            chunk = self.chunks[int(index)]

            results.append({
                "content": chunk["content"],
                "source": chunk["metadata"]["source"],
                "metadata": chunk["metadata"],
                "score": float(score)
            })

        return results


if __name__ == "__main__":

    retriever = PolicyRetriever()

    query = input("Enter a policy question: ")

    results = retriever.search_policy(
        query,
        top_k=3
    )

    print("\n--- Retrieved Policy Chunks ---")

    for rank, result in enumerate(
        results,
        start=1
    ):

        print(f"\nResult {rank}")

        print(f"Source: {result['source']}")

        print(
            f"Similarity score: "
            f"{result['score']:.4f}"
        )

        print(f"Content:\n{result['content']}")

        print("-" * 50)