import json
from typing import List
from app.rag.schemas import DocChunk
from app.rag.vector_store import get_vector_store


def ingest(jsonl_path: str) -> int:
    store = get_vector_store()
    chunks: List[DocChunk] = []
    with open(jsonl_path, "r", encoding="utf-8") as f:
        for line in f:
            data = json.loads(line)
            chunks.append(DocChunk(**data))
    store.upsert(chunks)
    return len(chunks)
