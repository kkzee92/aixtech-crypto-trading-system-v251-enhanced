# Architecture Overview (v251)

The system follows a zero-trust, paper-only design with clear separation of concerns.

## Layers

1. **Data Ingestion**: Normalized snapshots with multi-horizon indicators, anomaly scores, and regime flags. Sources are treated as untrusted.
2. **Multi-Agent Analysis**: Optional specialist agents receive only redacted contexts. Structured output validation applied.
3. **Strategy Modules**: Per-asset-class adaptive multi-factor logic with dynamic weighted confluence.
4. **Deterministic Risk Gate**: Hard rules that cannot be overridden by agents or strategies.
5. **Paper Execution**: Simulated fills only.
6. **Audit & Monitoring**: Immutable HMAC-chained logs with correlation IDs.

## Security Principles

- Least privilege
- Context redaction
- Input validation
- Immutable auditing
- Kill switches at multiple levels
- AI-agent harness isolation (patterns from zeekiankok92)
