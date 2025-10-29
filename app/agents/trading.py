from app.common.types import AgentSignal, AgentDecision
from typing import List


def decide(signals: List[AgentSignal]) -> AgentDecision:
    avg = sum(s.score for s in signals) / max(1, len(signals))
    if avg > 0.2:
        action = "buy"
    elif avg < -0.2:
        action = "sell"
    else:
        action = "hold"
    # Position proportional to confidence
    position_size = max(0.0, min(1.0, abs(avg)))
    return AgentDecision(action=action, position_size=position_size, confidence=abs(avg), signals=signals)
