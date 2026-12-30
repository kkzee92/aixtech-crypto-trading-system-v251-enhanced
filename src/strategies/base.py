"""Base strategy interface. All asset-class strategies inherit from this."""

from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseStrategy(ABC):
    """Abstract base for multi-factor trading strategies with adaptive confluence."""

    def __init__(self, config: Dict[str, Any] | None = None):
        self.config = config or {}

    @abstractmethod
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        """
        Consume a normalized market snapshot (with multi-horizon indicators and anomaly flags)
        and return a structured signal.

        Expected return shape:
        {
            "action": "buy" | "sell" | "hold",
            "confidence": 0.0-1.0,
            "size_hint": float,  # suggested fraction of equity; risk gate enforces limits
            "rationale": str,
            "metadata": dict
        }
        """
        raise NotImplementedError
