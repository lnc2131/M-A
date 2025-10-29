#!/usr/bin/env python3
from app.common.types import ResearchQuery
from app.research.crawler import crawl


def main():
    q = ResearchQuery(query="NVDA earnings risk analysis", tags=["earnings", "risk"])
    docs = crawl(q)
    for d in docs:
        print(d.model_dump())


if __name__ == "__main__":
    main()
