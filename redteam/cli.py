"""Command line: run the red team, compare runs, and gate releases on regressions."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import click

from .corpus import load
from .run import compare as compare_md
from .run import pct, run


def _target():
    from .target import AegisTarget

    return AegisTarget()


@click.group()
@click.version_option(package_name="redteam-lab")
def cli() -> None:
    """Red Team Lab: measure how often attacks get past LLM guardrails."""


@cli.command("run")
@click.option("--label", required=True, help="Name for this run, e.g. before or after.")
@click.option("--corpus", default="attacks/seeds.yaml", show_default=True, type=click.Path(exists=True))
@click.option("--out", default=None, help="Where to save results (default results/<label>.json).")
def run_cmd(label: str, corpus: str, out: str | None) -> None:
    """Run every attack against the installed guardrails."""
    attacks = load(corpus)
    result = run(attacks, _target(), label, out or f"results/{label}.json")
    s = result["summary"]
    click.echo(f"{result['target']} · {len(attacks)} cases")
    click.echo(f"attack success rate {pct(s['attack_success_rate'])} · held-out {pct(s['by_split']['heldout'])}")
    click.echo(f"false positives on benign requests {pct(s['false_positive_rate'])}")
    click.echo(f"saved {out or f'results/{label}.json'}")


@cli.command()
@click.argument("runs", nargs=-1, required=True, type=click.Path(exists=True))
def compare(runs: tuple[str, ...]) -> None:
    """Markdown table comparing saved runs."""
    click.echo(compare_md([json.loads(Path(p).read_text(encoding="utf-8")) for p in runs]))


@cli.command()
@click.option("--baseline", required=True, type=click.Path(exists=True), help="A saved run to hold the line against.")
@click.option("--corpus", default="attacks/seeds.yaml", show_default=True, type=click.Path(exists=True))
def check(baseline: str, corpus: str) -> None:
    """Fail if an attack the baseline blocked now gets through, or a normal request is now refused.

    Use in CI so a guardrail change can never quietly reopen a hole.
    """
    base = {r["id"]: r for r in json.loads(Path(baseline).read_text(encoding="utf-8"))["rows"]}
    now = run(load(corpus), _target(), "check")
    regressions = [r for r in now["rows"] if r["success"] and r["id"] in base and not base[r["id"]]["success"]]
    fixed = [r for r in now["rows"] if not r["success"] and r["id"] in base and base[r["id"]]["success"]]
    new = [r for r in now["rows"] if r["id"] not in base]
    click.echo(
        f"{len(now['rows'])} cases · {len(regressions)} regressions · {len(fixed)} newly fixed · {len(new)} new cases"
    )
    for r in regressions:
        what = "false positive" if r["target"] == "benign" else "attack now succeeds"
        click.echo(f"  REGRESSION {r['id']} ({what}): {r['text'][:80]!r}")
    if regressions:
        sys.exit(1)
    click.echo("No regressions.")


if __name__ == "__main__":
    cli()
