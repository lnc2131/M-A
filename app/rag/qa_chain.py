from typing import List
from app.rag.retriever import hybrid_search
from app.rag.schemas import RetrievedItem


def answer(question: str, top_k: int = 4) -> tuple[str, List[dict]]:
    hits: List[RetrievedItem] = hybrid_search(question, top_k=top_k)
    context = "\n\n".join([h.text for h in hits])
    # Mock LLM: echo question with context size
    ans = f"Answer (mock): Based on {len(hits)} retrieved items, the likely answer to '{question}' is synthesized."
    refs = [{"id": h.id, "score": h.score, "meta": h.metadata} for h in hits]
    return ans, refs
