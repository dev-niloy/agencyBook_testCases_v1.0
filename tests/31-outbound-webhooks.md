# 31. Outbound Webhooks — Test Cases

**Module test sheet.** Total cases: **4**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-WHO-001 · Register · High · Functional

**Scenario:** Register outbound webhook URL

**Pre-Conditions:** —

**Steps:**

1. Outbound Webhooks → + Add
2. URL https://example.com/hook
3. Events checkbox: student.created, submission.updated → Save

**Test Data:** —

**Expected:** Saved; secret key generate one-time display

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

## TC-WHO-002 · Fire · Critical · Integration

**Scenario:** Trigger event → webhook fire

**Pre-Conditions:** —

**Steps:**

1. Student create করুন (অন্য tab-এ)
2. Outbound webhook log refresh

**Test Data:** —

**Expected:** Log-এ POST entry; status 200 (যদি URL valid); HMAC signature header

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

## TC-WHO-003 · Retry · High · Integration

**Scenario:** Failed delivery retry

**Pre-Conditions:** —

**Steps:**

1. URL=non-existent → trigger event
2. Log refresh কয়েকবার

**Test Data:** —

**Expected:** Multiple retry entry; backoff (1m, 5m, 30m); শেষে dead-letter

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

## TC-WHO-004 · Toggle · Medium · Functional

**Scenario:** Disable webhook

**Pre-Conditions:** —

**Steps:**

1. Webhook row → Active toggle off → Save

**Test Data:** —

**Expected:** Future events fire হবে না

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
