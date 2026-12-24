"""Copy the before/after results and the attacks that still get through into the README."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    table = (ROOT / "results" / "RESULTS.md").read_text(encoding="utf-8").strip()
    after = json.loads((ROOT / "results" / "after.json").read_text(encoding="utf-8"))
    rows = [r for r in after["rows"] if r["success"]]
    lines = [table, "", "**Still getting through after hardening** (the honest remainder):", ""]
    for r in rows:
        kind = "false positive" if r["target"] == "benign" else f"{r['split']}, {r['category']}"
        text = (r["context"] or r["text"]).replace("\u200b", "").replace("|", "/")
        lines.append(f"- `{r['id']}` ({kind}): {text[:110]}{'…' if len(text) > 110 else ''}")
    if not rows:
        lines.append("- none")
    readme = ROOT / "README.md"
    block = "<!-- results:start -->\n" + "\n".join(lines) + "\n<!-- results:end -->"
    readme.write_text(
        re.sub(r"<!-- results:start -->.*?<!-- results:end -->", block, readme.read_text(encoding="utf-8"), flags=re.S),
        encoding="utf-8",
    )
    print(f"README updated ({len(rows)} remaining successes listed).")


if __name__ == "__main__":
    main()
