# 48. Performance & Cache — Test Cases

**Module test sheet.** Total cases: **7**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-PRF-001 · Latency · High · Performance

**Scenario:** List page load < 2 sec

**Pre-Conditions:** —

**Steps:**

1. F12 → Network → reload Visitors page

**Test Data:** —

**Expected:** DOMContentLoaded < 2 sec; main API call < 500ms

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

## TC-PRF-002 · Cache · Medium · Performance

**Scenario:** Repeat list call cache

**Pre-Conditions:** —

**Steps:**

1. Same list page navigate away + back

**Test Data:** —

**Expected:** Instant render; F12 Network-এ cache hit (304 / from cache)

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

## TC-PRF-003 · Cache · High · Performance

**Scenario:** Cache invalidate on CUD

**Pre-Conditions:** —

**Steps:**

1. List load
2. + Add new record
3. List page navigate away + back

**Test Data:** —

**Expected:** নতুন record visible (stale data নয়)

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

## TC-PRF-004 · Scale · High · Performance

**Scenario:** Large dataset 5K records pagination smooth

**Pre-Conditions:** —

**Steps:**

1. (Pre-seeded test agency 5K visitor) list

**Test Data:** —

**Expected:** Page load < 2 sec; pagination smooth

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

## TC-PRF-005 · Audit · Medium · Performance

**Scenario:** Lighthouse score > 80

**Pre-Conditions:** —

**Steps:**

1. F12 → Lighthouse → Generate report

**Test Data:** —

**Expected:** Performance > 80; Accessibility > 90; Best Practices > 85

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

## TC-PRF-006 · Console · High · Performance

**Scenario:** No console errors

**Pre-Conditions:** —

**Steps:**

1. F12 → Console tab
2. Navigate every module

**Test Data:** —

**Expected:** কোন red error; warning থাকতে পারে কিন্তু error না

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

## TC-PRF-007 · Memory · Low · Performance

**Scenario:** No memory leak (long session)

**Pre-Conditions:** —

**Steps:**

1. ১ ঘণ্টা use
2. F12 → Memory profiler

**Test Data:** —

**Expected:** Heap stable; not unbounded growth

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
