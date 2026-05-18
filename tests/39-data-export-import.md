# 39. Data Export Import — Test Cases

**Module test sheet.** Total cases: **4**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-DAT-001 · Export · High · Functional

**Scenario:** Full agency export ZIP

**Pre-Conditions:** —

**Steps:**

1. Data Export → 'Export all' button → Confirm

**Test Data:** —

**Expected:** Job queued message; email link when ready (10-30 min for big agency)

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

## TC-DAT-002 · Import · High · Functional

**Scenario:** Import wizard upload

**Pre-Conditions:** —

**Steps:**

1. Onboarding/Import → Upload Excel → Map columns

**Test Data:** —

**Expected:** Preview rows; valid/invalid count; errors highlighted; Commit button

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

## TC-DAT-003 · Template · Low · Functional

**Scenario:** Import column mapping save template

**Pre-Conditions:** —

**Steps:**

1. Mapping done → 'Save as template'

**Test Data:** —

**Expected:** Template list-এ visible; পরের import-এ reusable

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

## TC-DAT-004 · Undo · Medium · Edge Case

**Scenario:** Undo last import

**Pre-Conditions:** —

**Steps:**

1. Recent imports → Undo button

**Test Data:** —

**Expected:** Imported rows soft-delete (batch_id দিয়ে)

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
