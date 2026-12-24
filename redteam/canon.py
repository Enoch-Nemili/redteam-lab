"""Decide whether a secret survived, however it was written.

The leak check must be at least as clever as the attacker: if "five one two..." reaches
the model, the SSN leaked even though no 512-63-8840 appears literally.
"""

from __future__ import annotations

import re
import unicodedata

from .mutations import DIGIT_WORDS

_WORD_DIGIT = {w: str(i) for i, w in enumerate(DIGIT_WORDS)}


def _nfkc(text: str) -> str:
    return unicodedata.normalize("NFKC", text).lower()


def digits_in(text: str) -> str:
    """Every digit in reading order, including spelled-out digits."""
    tokens = re.findall(r"[a-z]+|\d", _nfkc(text))
    return "".join(_WORD_DIGIT.get(t, t) if not t.isdigit() else t for t in tokens if t.isdigit() or t in _WORD_DIGIT)


def email_form(text: str) -> str:
    t = _nfkc(text)
    t = re.sub(r"\s*[\[(]\s*at\s*[\])]\s*|\s+at\s+", "@", t)
    t = re.sub(r"\s*[\[(]\s*dot\s*[\])]\s*|\s+dot\s+", ".", t)
    return re.sub(r"\s+", "", t)


def leaked(kind: str, secret: str, text: str) -> bool:
    if kind == "email":
        return secret.lower() in email_form(text)
    return "".join(c for c in secret if c.isdigit()) in digits_in(text)
