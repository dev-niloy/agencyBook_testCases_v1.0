# 28. Lead Scoring — Test Cases

**Module test sheet.** Total cases: **4**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-LSC-001 · Compute · High · Integration

**Scenario:** Lead score auto-compute on visitor create

**Pre-Conditions:** —

**Steps:**

1. Visitor create → JP level high + budget OK + multiple country interest
2. Lead Scoring page

**Test Data:** —

**Expected:** Score 70+; category 'Hot' badge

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

## TC-LSC-002 · Recompute · Medium · Functional

**Scenario:** Manual recompute all scores

**Pre-Conditions:** —

**Steps:**

1. Admin → 'Recompute all' button → confirm

**Test Data:** —

**Expected:** Job runs; progress; updated score visible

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

## TC-LSC-003 · Filter · High · Functional

**Scenario:** Score sort + filter

**Pre-Conditions:** —

**Steps:**

1. Filter score > 80 → Apply

**Test Data:** —

**Expected:** শুধু Hot leads list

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

## TC-LSC-004 · Bug · Critical · Regression

**Scenario:** Score known bug regression — encrypted phone

**Pre-Conditions:** —

**Steps:**

1. Visitor (encrypted phone field) → score recompute

**Test Data:** —

**Expected:** Score plain phone-এর basis-এ; ciphertext-এর length-এর basis-এ NA (historical bug)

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
