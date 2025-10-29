from app.common.types import MarketSnapshot, AgentDecision
from app.agents.fundamental import analyze as fundamental_analyze
from app.agents.technical import analyze as technical_analyze
from app.agents.trading import decide as trading_decide
from app.agents.risk import assess as risk_assess, apply_risk


def run_playbook(snapshot: MarketSnapshot) -> AgentDecision:
    signals = []
    signals.append(fundamental_analyze(snapshot))
    signals.append(technical_analyze(snapshot))
    decision = trading_decide(signals)
    signals.append(risk_assess(snapshot))
    decision.signals = signals
    decision = apply_risk(decision, snapshot)
    return decision
