#!/usr/bin/env python3
"""Generate per-module markdown test files from the XLSX source.

Source of truth: AgencyBook_TestCases_v1.0.xlsx (repo root).
Output:          tests/NN-slug.md  (one file per module sheet)

SAFETY: this OVERWRITES tests/*.md. Run only to (re)scaffold from XLSX.
Once testers start filling results, do NOT re-run unless you have merged
results back into the XLSX first.
"""
import re
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "AgencyBook_TestCases_v1.0.xlsx"
TESTS = ROOT / "tests"

# 17 columns, header row index 3, data from row 4.
COLS = [
    "TC ID", "Module", "Sub-Module", "Scenario", "Pre-Conditions", "Steps",
    "Test Data", "Expected", "Priority", "Type", "Actual Result", "Status",
    "Severity", "Tester", "Date", "Bug ID", "Reviewer Comment",
]


def slug(name: str) -> str:
    """'02. Auth & Login' -> '02-auth-login'."""
    s = name.lower().replace("&", "and")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


def fmt_steps(text):
    if not text:
        return "_—_"
    lines = [ln.strip() for ln in str(text).splitlines() if ln.strip()]
    return "\n".join(lines) if lines else "_—_"


def cell(v):
    return "" if v is None else str(v).strip()


def main():
    if not XLSX.exists():
        sys.exit(f"ERROR: {XLSX} not found")
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    TESTS.mkdir(exist_ok=True)

    generated = []
    for name in wb.sheetnames:
        if name in ("0. README", "1. Summary"):
            continue
        ws = wb[name]
        rows = list(ws.iter_rows(values_only=True))
        # locate header row
        hdr = next((i for i, r in enumerate(rows) if r and r[0] == "TC ID"), None)
        if hdr is None:
            print(f"skip {name}: no header row")
            continue

        cases = []
        for r in rows[hdr + 1:]:
            if not r or not cell(r[0]):
                continue
            cases.append({COLS[i]: r[i] if i < len(r) else None
                           for i in range(len(COLS))})

        out = TESTS / f"{slug(name)}.md"
        lines = [
            f"# {name} — Test Cases",
            "",
            f"**Module test sheet.** Total cases: **{len(cases)}**  ",
            "Env: `https://demo.agencybook.net`  ",
            "",
            "How to fill: run the steps, set **Status** to one of "
            "`PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). "
            "On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / "
            "Steps / Expected — those come from the XLSX source.",
            "",
            "---",
            "",
        ]
        for c in cases:
            tcid = cell(c["TC ID"])
            lines += [
                f"## {tcid} · {cell(c['Sub-Module']) or '—'} · "
                f"{cell(c['Priority']) or '—'} · {cell(c['Type']) or '—'}",
                "",
                f"**Scenario:** {cell(c['Scenario']) or '—'}",
                "",
                f"**Pre-Conditions:** {cell(c['Pre-Conditions']) or '—'}",
                "",
                "**Steps:**",
                "",
                fmt_steps(c["Steps"]),
                "",
                f"**Test Data:** {('`' + cell(c['Test Data']) + '`') if cell(c['Test Data']) else '—'}",
                "",
                f"**Expected:** {cell(c['Expected']) or '—'}",
                "",
                "| Field | Value |",
                "|---|---|",
                "| Status | `PENDING` |",
                "| Actual Result | |",
                "| Severity | |",
                "| Tester | |",
                "| Date | |",
                "| Bug ID | |",
                "| Reviewer Comment | |",
                "",
                "---",
                "",
            ]
        out.write_text("\n".join(lines), encoding="utf-8")
        generated.append((out.name, len(cases)))
        print(f"wrote {out.name}  ({len(cases)} cases)")

    total = sum(n for _, n in generated)
    print(f"\nDONE: {len(generated)} files, {total} test cases")


if __name__ == "__main__":
    main()
