from app.common.types import MarketSnapshot, AgentSignal


def analyze(snapshot: MarketSnapshot) -> AgentSignal:
    # Volatility implies risk; penalize high volatility
    vol_penalty = min(1.0, snapshot.volatility / 0.05)
    base = 0.2 if snapshot.sentiment == "bullish" else (-0.2 if snapshot.sentiment == "bearish" else 0.0)
    score = max(-1.0, min(1.0, base - vol_penalty * 0.5))
    rationale = f"Sentiment {snapshot.sentiment}, vol {snapshot.volatility:.3f} => score {score:.2f}"
    return AgentSignal(agent="technical", score=score, rationale=rationale)
