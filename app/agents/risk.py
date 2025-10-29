from app.common.types import MarketSnapshot, AgentSignal, AgentDecision


def assess(snapshot: MarketSnapshot) -> AgentSignal:
    # Higher volatility => lower risk score
    score = max(-1.0, 1.0 - (snapshot.volatility / 0.02))
    return AgentSignal(agent="risk", score=score, rationale=f"Risk cap based on vol {snapshot.volatility:.3f}")


def apply_risk(decision: AgentDecision, snapshot: MarketSnapshot) -> AgentDecision:
    # Cap position inversely with volatility
    cap = max(0.1, min(1.0, 0.2 / max(0.01, snapshot.volatility)))
    adjusted = min(decision.position_size, cap)
    return AgentDecision(action=decision.action, position_size=adjusted, confidence=decision.confidence, signals=decision.signals)
