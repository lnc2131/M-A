#!/usr/bin/env python3
import sys
from app.rag.ingest import ingest


def main():
    if len(sys.argv) < 2:
        print("Usage: rag_ingest.py <chunks.jsonl>")
        sys.exit(1)
    n = ingest(sys.argv[1])
    print(f"Ingested {n} chunks.")


if __name__ == "__main__":
    main()
