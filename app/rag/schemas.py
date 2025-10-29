from pydantic import BaseModel
from typing import Dict, Any, List


class DocChunk(BaseModel):
    id: str
    text: str
    metadata: Dict[str, Any]


class RetrievedItem(BaseModel):
    id: str
    text: str
    score: float
    metadata: Dict[str, Any]
