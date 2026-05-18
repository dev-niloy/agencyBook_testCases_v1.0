# 42. Anomaly Detection — Test Cases

**Module test sheet.** Total cases: **3**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-ANO-001 · Detect · High · Security

**Scenario:** Failed login burst → anomaly entry

**Pre-Conditions:** —

**Steps:**

1. একই IP-এ ২০+ failed login (অন্য tab-এ চেষ্টা)
2. Anomaly page open (admin user)

**Test Data:** —

**Expected:** Alert entry: IP, attempt count, timestamp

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

## TC-ANO-002 · Device · Medium · Security

**Scenario:** New device login → owner notify

**Pre-Conditions:** —

**Steps:**

1. Incognito / অন্য browser থেকে login
2. Owner email/bell check

**Test Data:** —

**Expected:** Notification: 'New device login from X'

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

## TC-ANO-003 · Resolve · Low · Functional

**Scenario:** Anomaly review → mark resolved

**Pre-Conditions:** —

**Steps:**

1. Entry → 'Resolve' button → reason

**Test Data:** —

**Expected:** Status update; activity log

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
