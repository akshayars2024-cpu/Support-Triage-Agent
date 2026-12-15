import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer

CHUNKS_FILE = "data/chunks.jsonl"
EMB_FILE = "data/embeddings.npy"
MODEL_NAME = "all-MiniLM-L6-v2"


def load_chunks():
    with open(CHUNKS_FILE, encoding="utf-8") as f:
        return [json.loads(line) for line in f]


class SemanticSearch:
    def __init__(self):
        self.chunks = load_chunks()
        self.model = SentenceTransformer(MODEL_NAME)
        if os.path.exists(EMB_FILE):
            self.embeddings = np.load(EMB_FILE)
        else:
            texts = [c["text"] for c in self.chunks]
            self.embeddings = self.model.encode(
                texts, batch_size=64, show_progress_bar=True,
                normalize_embeddings=True,
            )
            np.save(EMB_FILE, self.embeddings)

    def search(self, query, top_k=3, domain=None):
        q = self.model.encode([query], normalize_embeddings=True)[0]
        scores = self.embeddings @ q
        ranked = np.argsort(-scores)
        results = []
        for i in ranked:
            if domain and self.chunks[i]["domain"] != domain:
                continue
            results.append((float(scores[i]), self.chunks[i]))
            if len(results) == top_k:
                break
        return results


if __name__ == "__main__":
    engine = SemanticSearch()
    query = input("Ask a question: ")
    for score, chunk in engine.search(query):
        print(f"\n[{score:.2f}] {chunk['domain']} | {chunk['source']}")
        print(chunk["text"][:300])