# 23. Users & Roles — Test Cases

**Module test sheet.** Total cases: **10**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-USR-001 · Create · Critical · Functional

**Scenario:** Owner — নতুন user create

**Pre-Conditions:** —

**Steps:**

1. Users menu → + Add User
2. Name, email, password, role dropdown → Save

**Test Data:** —

**Expected:** User created; toast; list-এ row; welcome email (if SMTP configured)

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

## TC-USR-002 · Create · High · Validation

**Scenario:** Email duplicate within agency

**Pre-Conditions:** —

**Steps:**

1. একই email আবার add চেষ্টা

**Test Data:** —

**Expected:** Error: 'এই email ইতিমধ্যে আছে'; create block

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

## TC-USR-003 · Role · High · Permission

**Scenario:** Role change — admin → manager

**Pre-Conditions:** —

**Steps:**

1. User edit → Role dropdown → 'Manager' select → Save
2. Logout → ওই user-এ login

**Test Data:** —

**Expected:** Permission update; কিছু module hidden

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

## TC-USR-004 · Deactivate · High · Functional

**Scenario:** User deactivate toggle

**Pre-Conditions:** —

**Steps:**

1. User → 'Active' toggle off → Save

**Test Data:** —

**Expected:** Login blocked; existing session revoke; পুরোনো cookie দিয়ে কোন menu click-এ /login redirect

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

## TC-USR-005 · Self · High · Edge Case

**Scenario:** Owner cannot delete নিজের account

**Pre-Conditions:** —

**Steps:**

1. Owner own profile → Delete button

**Test Data:** —

**Expected:** Button disabled / Error: 'নিজেকে delete করা যাবে না'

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

## TC-USR-006 · Self · Critical · Validation

**Scenario:** Last owner cannot demote

**Pre-Conditions:** —

**Steps:**

1. একটিই owner থাকলে role পাল্টে 'admin' set

**Test Data:** —

**Expected:** Error: 'অন্তত একজন owner থাকতে হবে'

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

## TC-USR-007 · Reset · Medium · Functional

**Scenario:** Admin force-reset user password

**Pre-Conditions:** —

**Steps:**

1. User detail → 'Reset Password' button → temporary pass display

**Test Data:** —

**Expected:** Temp pass show one-time + email; ওই user login-এ change-password prompt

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

## TC-USR-008 · Branch · High · Permission

**Scenario:** Branch assignment dropdown

**Pre-Conditions:** —

**Steps:**

1. User edit → Branch dropdown → 'Sylhet' → Save

**Test Data:** —

**Expected:** Save সফল; ওই user-এর সব list শুধু Sylhet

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

## TC-USR-009 · Audit · Medium · Integration

**Scenario:** Activity log per user

**Pre-Conditions:** —

**Steps:**

1. User detail → Activity tab

**Test Data:** —

**Expected:** Login history, edits, deletes — chronological list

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

## TC-USR-010 · Avatar · Low · Functional

**Scenario:** User avatar upload

**Pre-Conditions:** —

**Steps:**

1. Profile → avatar placeholder click → image upload

**Test Data:** —

**Expected:** Image preview; sidebar/topbar-এ update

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
