# 17. Attendance — Test Cases

**Module test sheet.** Total cases: **7**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-ATD-001 · Mark · Critical · Functional

**Scenario:** Attendance mark — single batch

**Pre-Conditions:** —

**Steps:**

1. Attendance page → batch dropdown select → date pick (today)
2. Student grid-এ প্রতিটার Present/Absent radio button choose
3. Save

**Test Data:** —

**Expected:** Toast 'Attendance saved'; list-এ entry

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

## TC-ATD-002 · Bulk · Medium · Functional

**Scenario:** 'Mark all present' shortcut button

**Pre-Conditions:** —

**Steps:**

1. Same screen → 'Mark all present' / 'সবাই উপস্থিত' button

**Test Data:** —

**Expected:** সব student auto-tick present; Save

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

## TC-ATD-003 · Past · High · Permission

**Scenario:** Past date attendance edit (admin only)

**Pre-Conditions:** —

**Steps:**

1. ৭+ দিন আগের date select করে attendance edit করুন

**Test Data:** —

**Expected:** Admin allow; non-admin disable / 'Permission নাই' toast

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

## TC-ATD-004 · Report · Medium · Functional

**Scenario:** Per student attendance % view

**Pre-Conditions:** —

**Steps:**

1. Student detail → Attendance tab

**Test Data:** —

**Expected:** % calculate; date range filter; calendar view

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

## TC-ATD-005 · Holiday · Low · Integration

**Scenario:** Holiday auto-skip in attendance form

**Pre-Conditions:** —

**Steps:**

1. Holiday list-এ যে date আছে সেটা select

**Test Data:** —

**Expected:** Form disable / 'এটা ছুটির দিন' note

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

## TC-ATD-006 · Import · Medium · Functional

**Scenario:** Attendance Excel import

**Pre-Conditions:** —

**Steps:**

1. Import option → date column + student rows Excel upload

**Test Data:** —

**Expected:** Validation report; valid row insert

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

## TC-ATD-007 · Multi-tenant · Critical · Security

**Scenario:** Attendance — অন্য agency batch দেখা যাবে না

**Pre-Conditions:** —

**Steps:**

1. agency-A teacher login → batch dropdown

**Test Data:** —

**Expected:** শুধু agency-A-র batch list; অন্য agency-র দেখাবে না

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
