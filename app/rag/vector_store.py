import hashlib
from typing import List, Tuple

import numpy as np
from app.common.config import settings
from app.rag.schemas import DocChunk, RetrievedItem


class MockVectorStore:
    def __init__(self):
        self._data: List[Tuple[str, np.ndarray, DocChunk]] = []

    def _embed(self, text: str) -> np.ndarray:
        if settings.use_mock_embeddings:
            # Hash-based deterministic embedding
            h = hashlib.sha256(text.encode()).digest()
            arr = np.frombuffer(h[:128], dtype=np.uint8).astype(np.float32)
            return arr / (np.linalg.norm(arr) + 1e-8)
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer(settings.embedding_model)
        vec = model.encode([text])[0]
        return vec / (np.linalg.norm(vec) + 1e-8)

    def upsert(self, chunks: List[DocChunk]) -> None:
        for c in chunks:
            self._data.append((c.id, self._embed(c.text), c))

    def search(self, query: str, top_k: int = 4) -> List[RetrievedItem]:
        if not self._data:
            return []
        q = self._embed(query)
        sims = []
        for _id, vec, chunk in self._data:
            sims.append((float(np.dot(q, vec)), _id, chunk))
        sims.sort(reverse=True)
        out = [RetrievedItem(id=_id, text=chunk.text, score=score, metadata=chunk.metadata) for score, _id, chunk in sims[:top_k]]
        return out


class MilvusVectorStore(MockVectorStore):
    def __init__(self):
        # For MVP, use mock behavior unless Milvus connectivity is later added
        super().__init__()


def get_vector_store():
    if settings.vector_store == "mock":
        return MockVectorStore()
    # Default to Milvus wrapper (mock behavior for MVP)
    return MilvusVectorStore()
