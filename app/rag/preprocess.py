import json
import os
import uuid
from typing import List
from app.rag.schemas import DocChunk


def simple_split(text: str, chunk_size: int = 400) -> List[str]:
    words = text.split()
    chunks = []
    current = []
    for w in words:
        current.append(w)
        if sum(len(x) + 1 for x in current) >= chunk_size:
            chunks.append(" ".join(current))
            current = []
    if current:
        chunks.append(" ".join(current))
    return chunks


def preprocess_txt(input_path: str, output_jsonl: str) -> None:
    with open(input_path, "r", encoding="utf-8") as f:
        text = f.read()
    chunks = [DocChunk(id=str(uuid.uuid4()), text=ch, metadata={"source": os.path.basename(input_path)}) for ch in simple_split(text)]
    with open(output_jsonl, "w", encoding="utf-8") as out:
        for c in chunks:
            out.write(json.dumps(c.model_dump()) + "\n")
