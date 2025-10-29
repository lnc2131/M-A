from typing import List
from app.common.types import ResearchQuery, ResearchDoc


class ResearchProvider:
    def search(self, query: ResearchQuery) -> List[ResearchDoc]:
        raise NotImplementedError
