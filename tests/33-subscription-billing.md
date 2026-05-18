# 33. Subscription Billing — Test Cases

**Module test sheet.** Total cases: **8**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-BIL-001 · View · High · Functional

**Scenario:** Current plan display

**Pre-Conditions:** —

**Steps:**

1. Subscription menu

**Test Data:** —

**Expected:** Plan name (Free/Pro/Enterprise), price, renewal date, features list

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

## TC-BIL-002 · Upgrade · Critical · Integration

**Scenario:** Upgrade Free → Pro

**Pre-Conditions:** —

**Steps:**

1. Pro card → 'Upgrade' button → checkout flow

**Test Data:** —

**Expected:** Stripe / manual checkout; payment success-এ tier='Pro'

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

## TC-BIL-003 · Upgrade · Critical · Functional

**Scenario:** Tier upgrade visible immediately

**Pre-Conditions:** —

**Steps:**

1. Successful payment-এর পর dashboard reload

**Test Data:** —

**Expected:** Tier badge change; locked features unlock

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

## TC-BIL-004 · Downgrade · High · Functional

**Scenario:** Downgrade Pro → Free

**Pre-Conditions:** —

**Steps:**

1. 'Downgrade' button → confirm with warning

**Test Data:** —

**Expected:** Effective at end of cycle; warning about feature loss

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

## TC-BIL-005 · Expired · Critical · Permission

**Scenario:** Subscription expired — read-only mode

**Pre-Conditions:** —

**Steps:**

1. (test environment) expired subscription state
2. Login + create চেষ্টা

**Test Data:** —

**Expected:** Top banner: 'Subscription expired'; create button block / 402 error toast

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

## TC-BIL-006 · Invoice · Medium · Functional

**Scenario:** Invoice history

**Pre-Conditions:** —

**Steps:**

1. Invoices tab

**Test Data:** —

**Expected:** Past invoices list; PDF download button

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

## TC-BIL-007 · RBAC · High · Permission

**Scenario:** Only owner access

**Pre-Conditions:** —

**Steps:**

1. admin → Subscription menu

**Test Data:** —

**Expected:** Hidden / 403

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

## TC-BIL-008 · Quota · High · Permission

**Scenario:** Quota — student limit per tier

**Pre-Conditions:** —

**Steps:**

1. Free=50 students; 51st create চেষ্টা

**Test Data:** —

**Expected:** Error: 'Student limit reached — upgrade required'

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
