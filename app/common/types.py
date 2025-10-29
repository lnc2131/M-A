from pydantic import BaseModel, Field
from typing import List, Optional, Literal, Dict, Any


class MarketSnapshot(BaseModel):
    symbol: str
    price: float
    pe_ratio: float
    sentiment: Literal["bullish", "bearish", "neutral"]
    volatility: float


class AgentSignal(BaseModel):
    agent: Literal["fundamental", "technical", "trading", "risk"]
    score: float
    rationale: str


class AgentDecision(BaseModel):
    action: Literal["buy", "sell", "hold"]
    position_size: float
    confidence: float
    signals: List[AgentSignal]


class ResearchQuery(BaseModel):
    query: str
    tags: List[str] = Field(default_factory=list)


class ResearchDoc(BaseModel):
    source: str
    title: str
    url: str
    summary: str
    risk_tags: List[str] = Field(default_factory=list)
    confidence: float = 0.5


class QARequest(BaseModel):
    question: str
    top_k: int = 4


class QAResponse(BaseModel):
    answer: str
    references: List[Dict[str, Any]]
