from typing import List
from app.common.config import settings
from app.common.types import ResearchQuery, ResearchDoc
from app.research.provider_base import ResearchProvider


class SerperProvider(ResearchProvider):
    def __init__(self):
        self.api_key = settings.serper_api_key

    def search(self, query: ResearchQuery) -> List[ResearchDoc]:
        if settings.use_mock_providers or not self.api_key:
            return [
                ResearchDoc(
                    source="serper",
                    title=f"Mock Serper result: {query.query}",
                    url="https://google.com/mock",
                    summary="Top web result summary.",
                    risk_tags=["news", "headline"],
                    confidence=0.6,
                )
            ]
        # Real call would go here
        return []
