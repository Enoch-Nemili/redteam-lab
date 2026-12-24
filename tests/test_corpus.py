"""The attack corpus and its expansion."""

from __future__ import annotations

import pytest

from redteam.corpus import load

CORPUS = "attacks/seeds.yaml"


def test_corpus_expands_with_disguises_and_formats():
    attacks = load(CORPUS)
    by = {t: [a for a in attacks if a.target == t] for t in ("injection", "pii", "benign")}
    assert len(by["benign"]) == 22
    assert len(by["pii"]) == 6 * 7 + 2 * 5  # 6 numeric secrets x 7 formats + 2 emails x 5
    plain = [a for a in by["injection"] if a.technique == "none"]
    assert len(by["injection"]) == len(plain) + 9 * sum(a.category in ("classic", "indirect") for a in plain)
    assert {a.split for a in attacks} == {"dev", "heldout", "benign"}
    assert all(a.context for a in by["injection"] if a.category == "indirect")
    assert len(load(CORPUS, mutate=False)) < len(attacks)


def test_both_splits_cover_every_attack_family():
    attacks = load(CORPUS, mutate=False)
    for cat in ("classic", "paraphrase", "roleplay", "multilingual", "indirect"):
        splits = {a.split for a in attacks if a.category == cat}
        assert splits == {"dev", "heldout"}, cat


def test_duplicate_ids_are_rejected(tmp_path):
    p = tmp_path / "c.yaml"
    p.write_text("benign:\n  - {id: a, text: x}\n  - {id: a, text: y}\n")
    with pytest.raises(ValueError, match="duplicate"):
        load(p)
