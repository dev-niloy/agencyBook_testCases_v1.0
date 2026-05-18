#!/usr/bin/env python3
"""Scan tests/*.md for Status tokens and regenerate PROGRESS.md.

Status token lives in each case's table row:  | Status | `PASS` |
Recognised: PENDING, PASS, FAIL, BLOCKED, RETEST.

Safe to run anytime — only reads tests/*.md, only writes PROGRESS.md.
"""
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"
OUT = ROOT / "PROGRESS.md"

STATUSES = ["PASS", "FAIL", "BLOCKED", "RETEST", "PENDING"]
STATUS_RE = re.compile(r"\|\s*Status\s*\|\s*`?(\w+)`?\s*\|", re.I)
TITLE_RE = re.compile(r"^#\s+(.*?)\s+—\s+Test Cases", re.M)


def scan(path: Path):
    text = path.read_text(encoding="utf-8")
    m = TITLE_RE.search(text)
    module = m.group(1) if m else path.stem
    counts = {s: 0 for s in STATUSES}
    for tok in STATUS_RE.findall(text):
        tok = tok.upper()
        counts[tok if tok in counts else "PENDING"] += 1
    counts["TOTAL"] = sum(counts.values())
    return module, counts


def bar(done, total, width=20):
    if total == 0:
        return "·" * width
    filled = round(done / total * width)
    return "█" * filled + "·" * (width - filled)


def main():
    files = sorted(TESTS.glob("*.md"))
    rows = []
    agg = {s: 0 for s in STATUSES}
    agg["TOTAL"] = 0
    for f in files:
        module, c = scan(f)
        rows.append((f.name, module, c))
        for k in agg:
            agg[k] += c[k]

    run = agg["TOTAL"] - agg["PENDING"]
    pct = (run / agg["TOTAL"] * 100) if agg["TOTAL"] else 0

    lines = [
        "# AgencyBook — Test Progress",
        "",
        f"_Generated {date.today().isoformat()} by `scripts/progress.py`. "
        "Do not edit by hand — re-run the script._",
        "",
        "## Overall",
        "",
        f"`{bar(run, agg['TOTAL'])}` **{run}/{agg['TOTAL']}** cases run ({pct:.0f}%)",
        "",
        "| Pass | Fail | Blocked | Re-Test | Pending | Total |",
        "|---|---|---|---|---|---|",
        f"| {agg['PASS']} | {agg['FAIL']} | {agg['BLOCKED']} | "
        f"{agg['RETEST']} | {agg['PENDING']} | {agg['TOTAL']} |",
        "",
        "## Per Module",
        "",
        "| Module | File | Pass | Fail | Blk | RT | Pend | Total | Progress |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for fname, module, c in rows:
        done = c["TOTAL"] - c["PENDING"]
        lines.append(
            f"| {module} | [{fname}](tests/{fname}) | {c['PASS']} | "
            f"{c['FAIL']} | {c['BLOCKED']} | {c['RETEST']} | {c['PENDING']} | "
            f"{c['TOTAL']} | `{bar(done, c['TOTAL'], 10)}` |"
        )
    lines += [
        "",
        "## Blockers / Fails",
        "",
        "Modules with open FAIL or BLOCKED cases — resolve before sign-off:",
        "",
    ]
    flagged = [(m, c) for _, m, c in rows if c["FAIL"] or c["BLOCKED"]]
    if flagged:
        for m, c in flagged:
            lines.append(f"- **{m}** — {c['FAIL']} fail, {c['BLOCKED']} blocked")
    else:
        lines.append("_None._")
    lines.append("")

    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {OUT.name}: {run}/{agg['TOTAL']} run, "
          f"{agg['PASS']} pass / {agg['FAIL']} fail / {agg['BLOCKED']} blocked")


if __name__ == "__main__":
    main()
