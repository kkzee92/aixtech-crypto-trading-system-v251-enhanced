"""DeFi technical + on-chain proxy strategy (v251)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    """Higher-risk strategy combining technicals with TVL/narrative proxies."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        tvl_change = market_snapshot.get("tvl_change", 0)
        adx = market_snapshot.get("adx", 20)
        anomaly = market_snapshot.get("anomaly_score", 0)

        action = "hold"
        confidence = 0.3
        size_hint = 0.0
        rationale = "No strong narrative or technical confluence."

        if tvl_change > 0.02 and adx > 25 and anomaly < 0.15:
            action = "buy"
            confidence = 0.60
            size_hint = 0.015  # smaller due to higher risk
            rationale = "Positive TVL momentum with trend strength; smart-contract risk noted."

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"tvl_change": tvl_change, "version": "v251"},
        }
