# 41. Notifications — Test Cases

**Module test sheet.** Total cases: **6**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-NOT-001 · Bell · High · UI/UX

**Scenario:** Bell icon unread count

**Pre-Conditions:** —

**Steps:**

1. Action that triggers notification (e.g. task assign by অন্য user)
2. Bell icon check

**Test Data:** —

**Expected:** Badge count increment; click → notification list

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

## TC-NOT-002 · Read · Medium · Functional

**Scenario:** Mark single notification read

**Pre-Conditions:** —

**Steps:**

1. Notification click

**Test Data:** —

**Expected:** Read state; bell badge decrement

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

## TC-NOT-003 · Bulk · Low · Functional

**Scenario:** Mark all read

**Pre-Conditions:** —

**Steps:**

1. 'Mark all' button

**Test Data:** —

**Expected:** All unread → read; badge zero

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

## TC-NOT-004 · Email · High · Integration

**Scenario:** Email notification — task assigned

**Pre-Conditions:** —

**Steps:**

1. Subscribe → task assigned event
2. Other user creates task assigned to me
3. Inbox check 1-2 min

**Test Data:** —

**Expected:** Email arrive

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

## TC-NOT-005 · Push · Low · Integration

**Scenario:** Push notification — PWA

**Pre-Conditions:** —

**Steps:**

1. PWA install + browser push permission grant
2. Trigger event

**Test Data:** —

**Expected:** Browser push notification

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

## TC-NOT-006 · Self · Low · Edge Case

**Scenario:** Self-action — no self notification

**Pre-Conditions:** —

**Steps:**

1. user-A self-assign task

**Test Data:** —

**Expected:** user-A's bell-এ এই notification আসবে না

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
