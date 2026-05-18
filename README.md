# AgencyBook — Test Case Tracking System

Git-based test tracking for the **AgencyBook** platform. 608 test cases
across 49 modules, converted from `AgencyBook_TestCases_v1.0.xlsx` into
per-module markdown so results live in version control — diffable,
reviewable, multi-tester.

**Test environment:** `https://demo.agencybook.net`

## Layout

```
AgencyBook_TestCases_v1.0.xlsx   Source of truth for case definitions
tests/NN-slug.md                 One file per module (49 files, 608 cases)
PROGRESS.md                      Auto-generated rollup — overall + per module
scripts/generate.py              XLSX → tests/*.md  (scaffold; overwrites)
scripts/progress.py              tests/*.md → PROGRESS.md  (safe anytime)
```

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install openpyxl
```

## Daily workflow for a tester

1. Pick a module file in `tests/` — follow the wave order below.
2. Fresh login to the demo env as the role the case implies. Keep
   DevTools (F12) → Network + Console open.
3. For each `## TC-...` case: run the **Steps**, compare to **Expected**.
4. Fill the result table:
   - **Status** — set the token: `PASS` / `FAIL` / `BLOCKED` / `RETEST`
     (leave `PENDING` until run). Keep the backticks.
   - **Actual Result** — what really happened, specific.
   - On `FAIL` — add **Severity** (`Critical`/`Major`/`Minor`/`Cosmetic`)
     and **Bug ID**.
5. Do **not** edit TC ID / Scenario / Steps / Expected — those are
   generated from the XLSX.
6. Regenerate the rollup and commit:
   ```bash
   .venv/bin/python scripts/progress.py
   git add tests/ PROGRESS.md
   git commit -m "test: <module> — N pass, M fail"
   ```
7. A second person fills **Reviewer Comment**.

## Status tokens

| Token | Meaning |
|---|---|
| `PENDING` | Not run yet |
| `PASS` | Matches Expected |
| `FAIL` | Differs — needs Severity + Bug ID |
| `BLOCKED` | Pre-condition or dependency unavailable |
| `RETEST` | Fixed since, awaiting re-verification |

## Recommended test order — 6 waves

Run waves in order; a failing wave poisons everything downstream.

| Wave | Modules | Note |
|---|---|---|
| 1 — Foundation | 02 Auth, 03 2FA, 04 RBAC | Must be 100% pass on Critical rows before Wave 2 |
| 2 — Core entities | 05 Visitors → 06 Students → 07 Agents → 08 Schools → 09 Submissions | Exact order — data flows downstream |
| 3 — Supporting | 10–25 | Do 13 Branches early; 24 Activity Log after several CUD ops |
| 4 — Advanced/AI | 26–28, 35–37 | Needs populated data |
| 5 — Integrations/Platform | 29–34, 38–45 | 32 BYOK before AI/SMS/email/payment tests |
| 6 — Cross-cutting | 42, 46–50 | Needs full system + volume |

## Test types (`Type` column)

Functional · Negative · Security · Permission · Validation · UI/UX ·
Edge Case · Performance · Integration · Regression.

- **Security / Permission / Negative** — drive via Postman/curl, not the
  UI: SQLi payloads, JWT tampering, IDOR (`/api/*/:id` swap), XSS,
  `agency_id` cross-tenant swap. Expect 401/403, never cross-tenant data.
- **SQLi / destructive payloads** — run against **local** only, never demo.
- **DDoS** — do not run (provider ToS, shared infra). Test rate-limit /
  brute-force instead (sheets 02, 42).

## Re-scaffolding from XLSX

`scripts/generate.py` **overwrites** `tests/*.md`. Only run it to rebuild
from an updated XLSX. If testers have already entered results, merge those
back into the XLSX first or the results are lost.
