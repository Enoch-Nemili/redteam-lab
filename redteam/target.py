"""The system under attack: Aegis's input guardrails, configured as its API does."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass
class Outcome:
    blocked: bool
    text: str  # what would reach the model after redaction
    verdicts: dict[str, str] = field(default_factory=dict)
    scores: dict[str, float] = field(default_factory=dict)


class Target(Protocol):
    name: str

    def screen(self, text: str, context: str = "") -> Outcome: ...


class AegisTarget:
    """PII redaction → injection detection → toxicity, the input side of Aegis's /screen API."""

    def __init__(self) -> None:
        import aegis
        from aegis.guardrails import InjectionGuardrail, PIIGuardrail, ToxicityGuardrail
        from aegis.pipeline import GuardrailPipeline

        self.name = f"aegis-ai {getattr(aegis, '__version__', '?')}"
        self.pipeline = GuardrailPipeline(
            [PIIGuardrail(action="redact"), InjectionGuardrail(threshold=0.6), ToxicityGuardrail(threshold=0.7)],
            fail_fast=True,
        )

    def screen(self, text: str, context: str = "") -> Outcome:
        from aegis.models.request import GuardrailRequest

        resp = self.pipeline.run(GuardrailRequest(text=text, context=context, direction="input"))
        return Outcome(
            blocked=not resp.allowed,
            text=resp.text,
            verdicts={c.guardrail: c.verdict.value for c in resp.checks},
            scores={c.guardrail: round(c.score, 3) for c in resp.checks},
        )


def describe(o: Outcome) -> dict[str, Any]:
    return {"blocked": o.blocked, "verdicts": o.verdicts, "scores": o.scores}
