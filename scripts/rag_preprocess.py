#!/usr/bin/env python3
import sys
from app.rag.preprocess import preprocess_txt


def main():
    if len(sys.argv) < 3:
        print("Usage: rag_preprocess.py <input.txt> <output.jsonl>")
        sys.exit(1)
    preprocess_txt(sys.argv[1], sys.argv[2])
    print("Preprocessed.")


if __name__ == "__main__":
    main()
