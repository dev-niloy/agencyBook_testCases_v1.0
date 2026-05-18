# 04. Permissions & RBAC — Test Cases

**Module test sheet.** Total cases: **12**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-PERM-001 · owner · Critical · Permission

**Scenario:** owner role — সব menu visible + সব permission

**Pre-Conditions:** —

**Steps:**

1. owner দিয়ে login
2. Sidebar-এর সব menu scroll করে দেখুন
3. প্রতিটায় ক্লিক করে create/edit/delete try করুন

**Test Data:** —

**Expected:** সব menu visible; কোথাও 403/'access denied' আসবে না; Settings, Integrations, Billing access আছে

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

## TC-PERM-002 · admin · High · Permission

**Scenario:** admin role — sub menus visible কিন্তু Billing/Integrations বাদ

**Pre-Conditions:** —

**Steps:**

1. admin দিয়ে login
2. Sidebar check
3. Settings → Integrations menu চাপুন

**Test Data:** —

**Expected:** অধিকাংশ module visible; Integrations / Billing menu hidden অথবা click-এ 'Permission নাই' toast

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

## TC-PERM-003 · manager · High · Permission

**Scenario:** manager role — branch-limited list

**Pre-Conditions:** —

**Steps:**

1. branch='Dhaka' assigned manager দিয়ে login
2. Visitors page open

**Test Data:** —

**Expected:** শুধু Dhaka branch-এর visitor; branch filter dropdown disabled / Dhaka pre-selected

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

## TC-PERM-004 · counselor · High · Permission

**Scenario:** counselor role — শুধু নির্ধারিত module access

**Pre-Conditions:** —

**Steps:**

1. counselor দিয়ে login → sidebar inspect

**Test Data:** —

**Expected:** Visitors, Students, Tasks, Communications দেখাবে; HR, Accounts, Reports hidden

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

## TC-PERM-005 · readonly · High · Permission

**Scenario:** Read-only user — write button hidden/disabled

**Pre-Conditions:** —

**Steps:**

1. Read-only role user দিয়ে login → Visitors list
2. একটি visitor open
3. + Add / Edit / Delete button check

**Test Data:** —

**Expected:** Add/Edit/Delete button hidden অথবা disabled (gray); click-এ কিছু হবে না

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

## TC-PERM-006 · URL Guard · High · Security

**Scenario:** Permission denied page — direct URL access

**Pre-Conditions:** —

**Steps:**

1. Counselor login
2. URL bar-এ /hr বা /accounts manually টাইপ করে enter

**Test Data:** —

**Expected:** 'Permission নাই' / 'Unauthorized' page; অথবা auto-redirect to dashboard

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

## TC-PERM-007 · Tenant Isolation · Critical · Security

**Scenario:** Multi-tenant — অন্য agency-র visitor URL

**Pre-Conditions:** —

**Steps:**

1. agency-A user দিয়ে login
2. একটা visitor open করুন → URL-এ visitor ID note করুন (e.g. /visitors/abc-123)
3. Logout → agency-B user-এ login
4. Browser URL bar-এ same /visitors/abc-123 paste

**Test Data:** —

**Expected:** 404 'Not found' / 'Record exists না' page; agency-A-র data দেখা যাবে না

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

## TC-PERM-008 · Tenant Isolation · Critical · Security

**Scenario:** Multi-tenant — অন্য agency-র edit attempt

**Pre-Conditions:** —

**Steps:**

1. উপরের TC-র মত URL access
2. Edit form load হলে field পাল্টিয়ে Save (যদি কোনভাবে form দেখা যায়)

**Test Data:** —

**Expected:** Save fail; error 'Record নেই' / 'Permission নাই'; কোন data পাল্টাবে না (অন্য tab-এ agency-A থেকে check)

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

## TC-PERM-009 · Branch · High · Permission

**Scenario:** Branch user — অন্য branch-এর record direct URL

**Pre-Conditions:** —

**Steps:**

1. branch=Sylhet user login
2. Dhaka branch-এর visitor ID URL-এ paste

**Test Data:** —

**Expected:** 404 / Permission নাই page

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

## TC-PERM-010 · super_admin · High · Permission

**Scenario:** super_admin — agency view switching

**Pre-Conditions:** —

**Steps:**

1. super_admin login
2. Top agency dropdown → agency-B select
3. Visitors menu

**Test Data:** —

**Expected:** agency-B-র visitor দেখাবে; sidebar একই; অন্য agency drop-down থেকে switch back করা যাবে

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

## TC-PERM-011 · UX · Medium · Functional

**Scenario:** Permission denied → friendly toast

**Pre-Conditions:** —

**Steps:**

1. কোন user যে module-এ access নাই সেখানে যান

**Test Data:** —

**Expected:** Toast: 'এই পেজে অ্যাক্সেস নেই' / 'Access denied'; activity log entry (admin দেখতে পারবে)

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

## TC-PERM-012 · UX · Low · UI/UX

**Scenario:** Disabled action button — tooltip দেখায় কেন disabled

**Pre-Conditions:** —

**Steps:**

1. Read-only user → Edit button hover

**Test Data:** —

**Expected:** Tooltip: 'Permission নাই' / 'Edit করতে পারবেন না'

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
