from keyword_search import KeywordSearch
from semantic_search import SemanticSearch

K = 60  # smoothing constant for rank fusion


class HybridSearch:
    def __init__(self):
        self.keyword = KeywordSearch()
        self.semantic = SemanticSearch()

    def search(self, query, top_k=3, domain=None, pool=20):
        fused = {}   # chunk id -> [score, chunk]
        for engine in (self.keyword, self.semantic):
            results = engine.search(query, top_k=pool, domain=domain)
            for rank, (_, chunk) in enumerate(results):
                entry = fused.setdefault(chunk["id"], [0.0, chunk])
                entry[0] += 1 / (K + rank + 1)
        ranked = sorted(fused.values(), key=lambda e: e[0], reverse=True)
        return [(score, chunk) for score, chunk in ranked[:top_k]]


if __name__ == "__main__":
    engine = HybridSearch()
    query = input("Ask a question: ")
    for score, chunk in engine.search(query):
        print(f"\n[{score:.4f}] {chunk['domain']} | {chunk['source']}")
        print(chunk["text"][:300])