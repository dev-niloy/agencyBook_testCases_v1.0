# 21. Pre-Departure — Test Cases

**Module test sheet.** Total cases: **4**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-PDP-001 · Checklist · High · Functional

**Scenario:** Pre-departure checklist add

**Pre-Conditions:** —

**Steps:**

1. Pre-Departure page → student select → checklist (visa OK, ticket booked, accommodation, briefing)
2. Save

**Test Data:** —

**Expected:** Entry created; progress % bar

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

## TC-PDP-002 · Reminder · Medium · Integration

**Scenario:** Departure date set + reminder

**Pre-Conditions:** —

**Steps:**

1. departure_date pick

**Test Data:** —

**Expected:** T-30, T-7, T-1 reminder schedule (yes/no UI badge)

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

## TC-PDP-003 · Briefing · Medium · Functional

**Scenario:** Briefing date → calendar event

**Pre-Conditions:** —

**Steps:**

1. briefing_date set → Save

**Test Data:** —

**Expected:** Calendar-এ event auto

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

## TC-PDP-004 · Status · High · Integration

**Scenario:** Departed status → student → Alumni

**Pre-Conditions:** —

**Steps:**

1. status='Departed' → Save

**Test Data:** —

**Expected:** Student moves to Alumni list (separate menu)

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
