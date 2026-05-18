# 24. Activity Log — Test Cases

**Module test sheet.** Total cases: **5**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-LOG-001 · List · High · Functional

**Scenario:** Activity Log list — reverse chrono

**Pre-Conditions:** —

**Steps:**

1. Activity Log menu

**Test Data:** —

**Expected:** Newest entries top-এ; user, action, entity, timestamp, IP column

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

## TC-LOG-002 · Filter · Medium · Functional

**Scenario:** Filter by user + entity + date range

**Pre-Conditions:** —

**Steps:**

1. Filter: user='admin1', entity='visitor', date 'last 7 days' → Apply

**Test Data:** —

**Expected:** Filtered list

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

## TC-LOG-003 · Diff · Medium · Functional

**Scenario:** Activity diff view (before/after)

**Pre-Conditions:** —

**Steps:**

1. Update entry click → expand

**Test Data:** —

**Expected:** JSON diff (before vs after) — colored (red removed, green added)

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

## TC-LOG-004 · Append-Only · Critical · Security

**Scenario:** No delete option (append-only)

**Pre-Conditions:** —

**Steps:**

1. Activity entry → Delete button খুঁজুন

**Test Data:** —

**Expected:** Delete button visible না; append-only enforced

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

## TC-LOG-005 · Privacy · Critical · Security

**Scenario:** Sensitive value masking

**Pre-Conditions:** —

**Steps:**

1. Password change activity log entry

**Test Data:** —

**Expected:** Value '****' masked; cleartext না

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
