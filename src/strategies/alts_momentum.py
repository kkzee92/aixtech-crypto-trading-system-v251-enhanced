"""Major alts momentum ranking strategy (v251)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    """Momentum + relative strength for major altcoins."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        rsi = market_snapshot.get("rsi", 50)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        relative = market_snapshot.get("relative_strength_btc", 1.0)
        adx = market_snapshot.get("adx", 20)

        action = "hold"
        confidence = 0.35
        size_hint = 0.0
        rationale = "Insufficient momentum."

        if rsi > 55 and volume_ratio > 1.2 and relative > 1.05 and adx > 23:
            action = "buy"
            confidence = 0.68
            size_hint = 0.02
            rationale = "Relative strength breakout with volume confirmation."

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"relative_strength": relative, "volume_ratio": volume_ratio, "version": "v251"},
        }
