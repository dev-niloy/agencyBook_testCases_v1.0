# 46. PWA Offline — Test Cases

**Module test sheet.** Total cases: **5**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-PWA-001 · Install · Medium · UI/UX

**Scenario:** PWA install prompt (Chrome/Edge)

**Pre-Conditions:** —

**Steps:**

1. First-time visit Chrome/Edge

**Test Data:** —

**Expected:** Address bar-এ install icon; 'Install AgencyBook' banner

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

## TC-PWA-002 · SW · High · Integration

**Scenario:** Service worker register

**Pre-Conditions:** —

**Steps:**

1. F12 → Application → Service Workers

**Test Data:** —

**Expected:** Active SW; status 'activated and is running'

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

## TC-PWA-003 · Offline · High · Edge Case

**Scenario:** Offline mode — cached read

**Pre-Conditions:** —

**Steps:**

1. List page load (online)
2. F12 → Network → Offline checkbox
3. Page refresh

**Test Data:** —

**Expected:** Cached data দেখাবে; OfflineBanner visible top-এ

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

## TC-PWA-004 · Sync · High · Edge Case

**Scenario:** Offline mutation queue

**Pre-Conditions:** —

**Steps:**

1. Offline → visitor create চেষ্টা
2. Save
3. Network online toggle
4. ১০ sec অপেক্ষা

**Test Data:** —

**Expected:** Offline-এ 'Queued' status; online হলে auto-flush; success toast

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

## TC-PWA-005 · Update · Medium · UI/UX

**Scenario:** SW update banner

**Pre-Conditions:** —

**Steps:**

1. New version deploy / cache clear

**Test Data:** —

**Expected:** Banner: 'New version available — refresh' button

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
