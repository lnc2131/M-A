#!/usr/bin/env python3
import sys
from app.rag.qa_chain import answer


def main():
    if len(sys.argv) < 2:
        print("Usage: qa_realtime.py <question>")
        sys.exit(1)
    q = " ".join(sys.argv[1:])
    ans, refs = answer(q)
    print(ans)
    print("References:")
    for r in refs:
        print(r)


if __name__ == "__main__":
    main()
