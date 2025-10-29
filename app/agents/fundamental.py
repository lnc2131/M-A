from app.common.types import MarketSnapshot, AgentSignal


def analyze(snapshot: MarketSnapshot) -> AgentSignal:
    # Higher PE suggests overvaluation; return negative score
    score = max(-1.0, min(1.0, 1.0 - (snapshot.pe_ratio / 20.0)))
    rationale = f"PE {snapshot.pe_ratio:.1f} vs 20 baseline => score {score:.2f}"
    return AgentSignal(agent="fundamental", score=score, rationale=rationale)
