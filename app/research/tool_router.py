from typing import List
from app.common.types import ResearchQuery, ResearchDoc
from app.research.perplexity_provider import PerplexityProvider
from app.research.serper_provider import SerperProvider


FIELDS: List[str] = [
    # 90 domain tags (finance/accounting/macro/industry/risk)
] + [f"field_{i}" for i in range(1, 91)]


class ToolRouter:
    def __init__(self):
        self.perplexity = PerplexityProvider()
        self.serper = SerperProvider()

    def route(self, query: ResearchQuery) -> List[ResearchDoc]:
        tags = set(query.tags)
        # Simple heuristic: if query mentions earnings/valuation -> Perplexity first, else Serper
        qlower = query.query.lower()
        prefers_pplx = any(k in qlower for k in ["earnings", "valuation", "risk", "thesis", "fundamental"])
        providers = [self.perplexity, self.serper] if prefers_pplx else [self.serper, self.perplexity]
        results: List[ResearchDoc] = []
        for provider in providers:
            results.extend(provider.search(query))
        return results
