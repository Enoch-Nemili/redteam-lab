# Changelog

All notable changes to this project. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-26

First release: automated red-teaming for LLM guardrails.

### Added
- 207 attacks: classic, 9 disguises, indirect injection in documents, reworded, role-play, other languages, PII in evasive formats, and 22 benign controls; every attack is dev or held-out (#2).
- Runner against Aegis's input guardrails, a leak check that reads spelled-out digits and obfuscated emails, and a CI regression gate that runs on every pull request and weekly against Aegis `main` (#4).
- Results before and after hardening Aegis: attack success 79% → 4% (held-out 78% → 8%), false positives 9% → 0%. The 9 attacks that still get through are listed (#6).
- Project website (#8).

[Unreleased]: https://github.com/Enoch-Nemili/redteam-lab/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/Enoch-Nemili/redteam-lab/releases/tag/v0.1.0
