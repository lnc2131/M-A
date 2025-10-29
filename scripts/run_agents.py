#!/usr/bin/env python3
from app.common.types import MarketSnapshot
from app.agents.orchestrator import run_playbook


def main():
    snap = MarketSnapshot(symbol="AAPL", price=180.0, pe_ratio=24.0, sentiment="bullish", volatility=0.02)
    decision = run_playbook(snap)
    print(decision.model_dump_json(indent=2))


if __name__ == "__main__":
    main()
