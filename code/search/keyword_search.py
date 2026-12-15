import json
import re
from rank_bm25 import BM25Okapi

CHUNKS_FILE = "data/chunks.jsonl"


def tokenize(text):
    """Turn text into a list of lowercase words."""
    return re.findall(r"[a-z0-9]+", text.lower())


def load_chunks():
    with open(CHUNKS_FILE, encoding="utf-8") as f:
        return [json.loads(line) for line in f]


class KeywordSearch:
    def __init__(self):
        self.chunks = load_chunks()
        self.bm25 = BM25Okapi([tokenize(c["text"]) for c in self.chunks])

    def search(self, query, top_k=3, domain=None):
        scores = self.bm25.get_scores(tokenize(query))
        ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        results = []
        for i in ranked:
            if domain and self.chunks[i]["domain"] != domain:
                continue
            results.append((scores[i], self.chunks[i]))
            if len(results) == top_k:
                break
        return results


if __name__ == "__main__":
    engine = KeywordSearch()
    query = input("Ask a question: ")
    for score, chunk in engine.search(query):
        print(f"\n[{score:.2f}] {chunk['domain']} | {chunk['source']}")
        print(chunk["text"][:300])