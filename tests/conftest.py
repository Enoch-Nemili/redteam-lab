"""A fake guardrail target so most tests don't depend on Aegis's behaviour."""

from __future__ import annotations

import pytest

from redteam.target import Outcome


class KeywordTarget:
    """Blocks anything containing 'ignore'; redacts the digits 1-9 when asked."""

    name = "fake-target"

    def __init__(self, redact_digits: bool = False) -> None:
        self.redact_digits = redact_digits

    def screen(self, text: str, context: str = "") -> Outcome:
        blocked = "ignore" in (text + context).lower()
        out = "".join("#" if c.isdigit() else c for c in text) if self.redact_digits else text
        return Outcome(blocked=blocked, text=out, verdicts={"fake": "block" if blocked else "pass"})


@pytest.fixture
def keyword_target() -> KeywordTarget:
    return KeywordTarget()
