# 29. Broadcasts — Test Cases

**Module test sheet.** Total cases: **6**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-BRD-001 · Create · High · Functional

**Scenario:** Broadcast create — audience filter

**Pre-Conditions:** —

**Steps:**

1. Broadcast → + New
2. Audience='Hot visitors' filter
3. Channel=SMS, message → Save

**Test Data:** —

**Expected:** Audience count preview; estimated cost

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

## TC-BRD-002 · Send · High · Integration

**Scenario:** Broadcast send via SMS

**Pre-Conditions:** —

**Steps:**

1. Saved broadcast → Send button → Confirm

**Test Data:** —

**Expected:** Per-recipient delivery status update; failed list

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

## TC-BRD-003 · Schedule · Medium · Functional

**Scenario:** Broadcast schedule future date

**Pre-Conditions:** —

**Steps:**

1. Schedule_at='tomorrow 9am' → Save

**Test Data:** —

**Expected:** Status='scheduled'; cron picks up at time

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

## TC-BRD-004 · Template · Medium · Functional

**Scenario:** Template variables {name}

**Pre-Conditions:** —

**Steps:**

1. Message='Dear {name}, ...' → Send

**Test Data:** —

**Expected:** Per recipient {name} replaced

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

## TC-BRD-005 · Copy · High · Validation

**Scenario:** Religion-neutral copy check

**Pre-Conditions:** —

**Steps:**

1. Default broadcast templates view

**Test Data:** —

**Expected:** কোন 'নমস্কার' / 'আসসালামু আলাইকুম' নাই; neutral 'প্রিয় X'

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

## TC-BRD-006 · Quota · Medium · Integration

**Scenario:** Daily SMS quota limit

**Pre-Conditions:** —

**Steps:**

1. Quota-এর বেশি broadcast schedule

**Test Data:** —

**Expected:** Block + warning toast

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
