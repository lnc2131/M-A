from typing import List
from app.common.config import settings
from app.common.types import ResearchQuery, ResearchDoc
from app.research.provider_base import ResearchProvider


class PerplexityProvider(ResearchProvider):
    def __init__(self):
        self.api_key = settings.perplexity_api_key

    def search(self, query: ResearchQuery) -> List[ResearchDoc]:
        if settings.use_mock_providers or not self.api_key:
            return [
                ResearchDoc(
                    source="perplexity",
                    title=f"Mock PPLX insight: {query.query}",
                    url="https://perplexity.ai/mock",
                    summary="Canned research summary with risk factors and references.",
                    risk_tags=["macro", "liquidity"],
                    confidence=0.7,
                )
            ]
        # Real call would go here
        return []
