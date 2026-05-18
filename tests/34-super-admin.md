# 34. Super Admin — Test Cases

**Module test sheet.** Total cases: **7**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-SAD-001 · List · Critical · Permission

**Scenario:** Super admin agency list

**Pre-Conditions:** —

**Steps:**

1. super_admin → Super Admin menu

**Test Data:** —

**Expected:** All agencies: name, owner, tier, user count, MRR, status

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

## TC-SAD-002 · Create · Critical · Functional

**Scenario:** Create new agency

**Pre-Conditions:** —

**Steps:**

1. + Add Agency → name, owner email, tier select → Save

**Test Data:** —

**Expected:** Agency + owner user + initial branch auto-create; welcome email to owner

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

## TC-SAD-003 · Disable · Critical · Functional

**Scenario:** Disable agency

**Pre-Conditions:** —

**Steps:**

1. Agency row → Disable toggle → Confirm

**Test Data:** —

**Expected:** All users login blocked; data preserved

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

## TC-SAD-004 · Impersonate · High · Security

**Scenario:** Impersonate agency owner

**Pre-Conditions:** —

**Steps:**

1. Agency → 'Login as owner' button → Confirm

**Test Data:** —

**Expected:** Auto-switch to owner view; impersonation banner top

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

## TC-SAD-005 · Audit · High · Functional

**Scenario:** Global activity log (cross-agency)

**Pre-Conditions:** —

**Steps:**

1. Super Admin → Activity → All agencies

**Test Data:** —

**Expected:** Cross-agency log entries; filter by agency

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

## TC-SAD-006 · RBAC · Critical · Permission

**Scenario:** Super Admin menu hidden for non-super

**Pre-Conditions:** —

**Steps:**

1. owner login → sidebar check

**Test Data:** —

**Expected:** Super Admin menu নাই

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

## TC-SAD-007 · URL Guard · Critical · Security

**Scenario:** Direct URL /super-admin → non-super

**Pre-Conditions:** —

**Steps:**

1. owner login → URL bar /super-admin

**Test Data:** —

**Expected:** Permission denied page / redirect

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
