# 38. Settings — Test Cases

**Module test sheet.** Total cases: **6**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-SET-001 · Profile · High · Functional

**Scenario:** Agency profile edit

**Pre-Conditions:** —

**Steps:**

1. Settings → Profile → name, logo upload, address → Save

**Test Data:** —

**Expected:** Save toast; logo top-left update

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

## TC-SET-002 · Theme · Medium · UI/UX

**Scenario:** Theme toggle dark/light

**Pre-Conditions:** —

**Steps:**

1. Top-bar theme switcher icon

**Test Data:** —

**Expected:** UI dark/light mode; preference persist (refresh-এ remain)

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

## TC-SET-003 · i18n · High · UI/UX

**Scenario:** Language toggle Bengali/English

**Pre-Conditions:** —

**Steps:**

1. Language switcher → English

**Test Data:** —

**Expected:** All UI English; persist after refresh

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

## TC-SET-004 · Notify · Medium · Functional

**Scenario:** Notification preferences

**Pre-Conditions:** —

**Steps:**

1. Settings → Notifications → email/SMS/push toggle → Save

**Test Data:** —

**Expected:** Save toast; only enabled channels send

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

## TC-SET-005 · Currency · Medium · Functional

**Scenario:** Default currency setting

**Pre-Conditions:** —

**Steps:**

1. Settings → Currency → JPY select → Save

**Test Data:** —

**Expected:** Accounts module-এ display update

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

## TC-SET-006 · TZ · Low · Functional

**Scenario:** Working hours / timezone

**Pre-Conditions:** —

**Steps:**

1. Timezone dropdown → 'Asia/Tokyo' → Save

**Test Data:** —

**Expected:** Calendar + reminders timezone update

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
