"""ETH multi-horizon adaptive trend strategy (v251)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class ETHTrendStrategy(BaseStrategy):
    """Trend + relative strength strategy for Ethereum."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        # Similar to BTC but with funding and relative strength awareness
        rsi = market_snapshot.get("rsi", 50)
        adx = market_snapshot.get("adx", 20)
        relative = market_snapshot.get("eth_btc_relative", 1.0)
        funding = market_snapshot.get("funding_rate", 0)

        action = "hold"
        confidence = 0.4
        size_hint = 0.0
        rationale = "Neutral conditions."

        if adx > 25 and 45 < rsi < 70 and relative > 1.0 and abs(funding) < 0.0005:
            action = "buy"
            confidence = 0.72
            size_hint = 0.025
            rationale = "Strong trend with positive ETH/BTC relative and controlled funding."

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"relative": relative, "funding": funding, "version": "v251"},
        }
