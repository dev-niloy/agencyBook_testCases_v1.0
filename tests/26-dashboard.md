# 26. Dashboard — Test Cases

**Module test sheet.** Total cases: **8**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-DSH-001 · KPI · Critical · Functional

**Scenario:** Dashboard KPI cards load

**Pre-Conditions:** —

**Steps:**

1. Login → /dashboard auto land

**Test Data:** —

**Expected:** Cards: Total Visitors, Students, Submissions, Pending Tasks; loading skeleton শেষে number; click-able navigate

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

## TC-DSH-002 · Feed · High · Functional

**Scenario:** Recent activity feed

**Pre-Conditions:** —

**Steps:**

1. Activity feed widget scroll

**Test Data:** —

**Expected:** Last 10 activity reverse chrono; user + action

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

## TC-DSH-003 · Branch · High · Permission

**Scenario:** Branch user filtered view

**Pre-Conditions:** —

**Steps:**

1. branch user dashboard

**Test Data:** —

**Expected:** শুধু own branch numbers; অন্য branch counts hidden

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

## TC-DSH-004 · Chart · Medium · UI/UX

**Scenario:** Visitor trend chart

**Pre-Conditions:** —

**Steps:**

1. Chart widget → tooltip hover, zoom

**Test Data:** —

**Expected:** 30-day trend; tooltip per day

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

## TC-DSH-005 · Widget · High · Functional

**Scenario:** Today's follow-ups widget

**Pre-Conditions:** —

**Steps:**

1. last_follow_up=today visitor count widget click

**Test Data:** —

**Expected:** Filtered visitor list page open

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

## TC-DSH-006 · Widget · Medium · Functional

**Scenario:** Overdue tasks widget

**Pre-Conditions:** —

**Steps:**

1. Widget click

**Test Data:** —

**Expected:** Overdue task list filtered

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

## TC-DSH-007 · Perf · High · Performance

**Scenario:** Dashboard load time performance

**Pre-Conditions:** —

**Steps:**

1. F12 → Network → Disable cache → reload

**Test Data:** —

**Expected:** Page load < 3 sec; subsequent reload < 1 sec (cache)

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

## TC-DSH-008 · Filter · Medium · Functional

**Scenario:** Date range filter on Dashboard

**Pre-Conditions:** —

**Steps:**

1. Date range picker → 'Last 30 days' → 'This month' switch

**Test Data:** —

**Expected:** Widgets re-compute; numbers update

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
