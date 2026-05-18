# 50. Reports — Test Cases

**Module test sheet.** Total cases: **4**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-RPT-001 · List · Medium · Functional

**Scenario:** Reports landing list

**Pre-Conditions:** —

**Steps:**

1. Reports menu

**Test Data:** —

**Expected:** Cards: P&L, Outstanding, Conversion, Agent commission, Attendance, Salary

| Field | Value |
|---|---|
| Status | `PENDING` |
| Actual Result | |
| Severity | |
| Tester | |
| Date | |
| Bug ID | |
| Reviewer Comment | |

---

## TC-RPT-002 · Export · High · Functional

**Scenario:** Run report + Excel export

**Pre-Conditions:** —

**Steps:**

1. Report open → date range → Run → Export Excel

**Test Data:** —

**Expected:** Excel download; data matches UI

| Field | Value |
|---|---|
| Status | `PENDING` |
| Actual Result | |
| Severity | |
| Tester | |
| Date | |
| Bug ID | |
| Reviewer Comment | |

---

## TC-RPT-003 · Branch · High · Permission

**Scenario:** Branch user — auto-filtered report

**Pre-Conditions:** —

**Steps:**

1. Manager branch=Sylhet → run report

**Test Data:** —

**Expected:** Auto branch filter Sylhet

| Field | Value |
|---|---|
| Status | `PENDING` |
| Actual Result | |
| Severity | |
| Tester | |
| Date | |
| Bug ID | |
| Reviewer Comment | |

---

## TC-RPT-004 · Schedule · Low · Integration

**Scenario:** Recurring email report schedule

**Pre-Conditions:** —

**Steps:**

1. Schedule → 'Weekly Monday email'

**Test Data:** —

**Expected:** Cron picks up; email PDF

| Field | Value |
|---|---|
| Status | `PENDING` |
| Actual Result | |
| Severity | |
| Tester | |
| Date | |
| Bug ID | |
| Reviewer Comment | |

---
