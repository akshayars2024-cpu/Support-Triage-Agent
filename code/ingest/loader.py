import json
from pathlib import Path

DATA_DIR = Path("data")
OUT_FILE = Path("data/chunks.jsonl")
MAX_CHARS = 1200  # max size of one chunk


def load_docs():
    """Walk data/ and yield (domain, path, text) for each doc."""
    for path in DATA_DIR.rglob("*.md"):
        domain = path.relative_to(DATA_DIR).parts[0]  # hackerrank / claude / visa
        yield domain, path, path.read_text(encoding="utf-8", errors="ignore")


def chunk_text(text):
    """Split text into chunks at paragraph breaks, up to MAX_CHARS each."""
    chunks, current = [], ""
    for para in text.split("\n\n"):
        if len(current) + len(para) > MAX_CHARS and current:
            chunks.append(current.strip())
            current = ""
        current += para + "\n\n"
    if current.strip():
        chunks.append(current.strip())
    return chunks


def build_chunks():
    count = 0
    with OUT_FILE.open("w", encoding="utf-8") as f:
        for domain, path, text in load_docs():
            for i, chunk in enumerate(chunk_text(text)):
                record = {
                    "id": f"{path}::{i}",
                    "domain": domain,
                    "source": str(path),
                    "text": chunk,
                }
                f.write(json.dumps(record) + "\n")
                count += 1
    print(f"Wrote {count} chunks to {OUT_FILE}")


if __name__ == "__main__":
    build_chunks()


google-genai