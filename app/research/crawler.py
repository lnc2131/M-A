from typing import List
from app.common.types import ResearchQuery, ResearchDoc
from app.research.tool_router import ToolRouter


def crawl(query: ResearchQuery) -> List[ResearchDoc]:
    router = ToolRouter()
    docs = router.route(query)
    return docs
