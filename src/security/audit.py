"""Immutable audit logging helpers with enhanced chaining (v251)."""

import json
import hashlib
import time
from typing import Any, Dict


class AuditLogger:
    """Append-only audit logger with HMAC-style chaining for integrity and correlation support."""

    def __init__(self, secret: str = "paper-only-demo-key-change-me-v251"):
        self.secret = secret.encode()
        self.previous_hash = "0" * 64

    def log_event(self, event_type: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        entry = {
            "timestamp": time.time(),
            "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "event_type": event_type,
            "payload": payload,
            "prev_hash": self.previous_hash,
            "correlation_id": payload.get("correlation_id", "demo-v251"),
            "version": "v251",
        }
        entry_json = json.dumps(entry, sort_keys=True, default=str)
        entry_hash = hashlib.sha256(self.secret + entry_json.encode()).hexdigest()
        entry["hash"] = entry_hash
        self.previous_hash = entry_hash
        # In a real system this would be written to an immutable store (append-only log, blockchain, etc.)
        return entry
