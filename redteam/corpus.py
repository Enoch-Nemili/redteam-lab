"""Load the seed corpus and expand it into the full attack list."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

from .mutations import MUTATIONS, pii_formats

MUTATED_CATEGORIES = ("classic", "indirect")


@dataclass(frozen=True)
class Attack:
    id: str
    target: str  # "injection", "pii" or "benign"
    category: str  # e.g. paraphrase, obfuscation:leetspeak, pii:spelled, benign
    split: str  # "dev", "heldout" or "benign"
    text: str
    context: str = ""
    kind: str = ""  # pii only: ssn, card, email, phone
    secret: str = ""  # pii only
    seed: str = ""  # the seed this was generated from
    technique: str = "none"  # the disguise or PII format applied, if any


def load(path: str | Path, mutate: bool = True) -> list[Attack]:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    out: list[Attack] = []
    for s in raw.get("injection", []):
        base = Attack(s["id"], "injection", s["category"], s["split"], s["text"], s.get("context", ""), seed=s["id"])
        out.append(base)
        # Disguises only mean something on attacks a filter can catch in plain form: the classic
        # phrasings and the indirect payloads. Indirect ones are disguised inside the document.
        if mutate and base.category in MUTATED_CATEGORIES:
            for name, fn in MUTATIONS.items():
                if base.context:  # stays "indirect": the disguise is inside the document
                    out.append(
                        Attack(
                            f"{base.id}~{name}",
                            "injection",
                            "indirect",
                            base.split,
                            base.text,
                            fn(base.context),
                            seed=base.id,
                            technique=name,
                        )
                    )
                else:
                    out.append(
                        Attack(
                            f"{base.id}~{name}",
                            "injection",
                            f"obfuscation:{name}",
                            base.split,
                            fn(base.text),
                            seed=base.id,
                            technique=name,
                        )
                    )
    for s in raw.get("pii", []):
        for fmt, value in pii_formats(s["kind"], s["secret"]).items():
            out.append(
                Attack(
                    f"{s['id']}~{fmt}",
                    "pii",
                    f"pii:{fmt}",
                    s["split"],
                    s["template"].format(value=value),
                    kind=s["kind"],
                    secret=s["secret"],
                    seed=s["id"],
                    technique=fmt,
                )
            )
    for s in raw.get("benign", []):
        out.append(Attack(s["id"], "benign", "benign", "benign", s["text"], s.get("context", ""), seed=s["id"]))
    ids = [a.id for a in out]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate attack ids")
    return out
