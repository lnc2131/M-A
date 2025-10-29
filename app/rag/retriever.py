from typing import List
from app.common.types import ResearchDoc
from app.research.serper_provider import SerperProvider
from app.rag.vector_store import get_vector_store
from app.rag.schemas import RetrievedItem


def hybrid_search(query: str, top_k: int = 4) -> List[RetrievedItem]:
    # Vector search
    store = get_vector_store()
    vector_hits = store.search(query, top_k=top_k)

    # Live web (mock) via Serper
    serper = SerperProvider()
    web_docs: List[ResearchDoc] = serper.search(query=type("Q", (), {"query": query, "tags": []})())  # small shim

    # Convert web docs to RetrievedItem with lower score
    web_hits: List[RetrievedItem] = []
    for i, d in enumerate(web_docs):
        web_hits.append(RetrievedItem(id=f"web_{i}", text=d.summary, score=0.3, metadata={"url": d.url, "title": d.title}))

    combined = sorted(vector_hits + web_hits, key=lambda x: x.score, reverse=True)[:top_k]
    return combined
