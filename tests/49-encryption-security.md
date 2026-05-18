# 49. Encryption Security — Test Cases

**Module test sheet.** Total cases: **5**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-ENC-001 · Decrypt · Critical · Security

**Scenario:** Phone field plaintext in API response

**Pre-Conditions:** —

**Steps:**

1. Visitor list page → F12 → Network tab → /api/visitors call → Response JSON
2. phone field দেখুন

**Test Data:** —

**Expected:** Plaintext phone (e.g. 01712345678); 'enc::xxx' format leak হবে না (auto-decrypt)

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

## TC-ENC-002 · Decrypt · Critical · Security

**Scenario:** Decrypt coverage — সব list endpoint

**Pre-Conditions:** —

**Steps:**

1. Visitors, Students, HR, Agents, Partners — প্রতিটার API response check

**Test Data:** —

**Expected:** সব sensitive field plaintext; কোথাও enc:: leak নেই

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

## TC-ENC-003 · Search · High · Edge Case

**Scenario:** Search by phone (encrypted field)

**Pre-Conditions:** —

**Steps:**

1. Visitors list → search box-এ phone numeric টাইপ

**Test Data:** —

**Expected:** Result match হবে; কোন partial match miss নয়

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

## TC-ENC-004 · Bug · High · Regression

**Scenario:** Address field encryption (branches/partners regression check)

**Pre-Conditions:** —

**Steps:**

1. Branch create with address → list/detail check

**Test Data:** —

**Expected:** Address visible plaintext; encrypted in DB but decrypted in UI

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

## TC-ENC-005 · Privacy · Critical · Security

**Scenario:** Activity log shows masked sensitive value

**Pre-Conditions:** —

**Steps:**

1. Password change activity entry

**Test Data:** —

**Expected:** Value '****' masked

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
