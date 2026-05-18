# 45. Student Portal — Test Cases

**Module test sheet.** Total cases: **6**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-STP-001 · Login · Critical · Functional

**Scenario:** Student portal login (separate URL)

**Pre-Conditions:** —

**Steps:**

1. /student-login URL → student credentials

**Test Data:** —

**Expected:** Student dashboard (separate from staff dashboard)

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

## TC-STP-002 · Profile · High · Functional

**Scenario:** View own profile (read-mostly)

**Pre-Conditions:** —

**Steps:**

1. Profile tab

**Test Data:** —

**Expected:** Own data; some fields editable, sensitive read-only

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

## TC-STP-003 · Upload · High · Functional

**Scenario:** Upload required document

**Pre-Conditions:** —

**Steps:**

1. Submission tab → missing doc → upload

**Test Data:** —

**Expected:** Upload + admin notification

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

## TC-STP-004 · Status · High · Functional

**Scenario:** View submission status (pipeline)

**Pre-Conditions:** —

**Steps:**

1. Submissions tab

**Test Data:** —

**Expected:** Pipeline visual; current step highlight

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

## TC-STP-005 · Isolation · Critical · Security

**Scenario:** Cannot view other students

**Pre-Conditions:** —

**Steps:**

1. URL bar-এ অন্য student ID paste

**Test Data:** —

**Expected:** 403 / 'Permission নাই' page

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

## TC-STP-006 · Message · Medium · Functional

**Scenario:** Message to counselor

**Pre-Conditions:** —

**Steps:**

1. Message tab → write → Send

**Test Data:** —

**Expected:** communications entry; counselor staff dashboard-এ visible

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
