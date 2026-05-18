# 47. UI Responsive i18n — Test Cases

**Module test sheet.** Total cases: **11**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-UI-001 · Mobile · High · UI/UX

**Scenario:** Mobile (375px) sidebar drawer

**Pre-Conditions:** —

**Steps:**

1. F12 → Device toolbar → iPhone SE
2. Hamburger icon click

**Test Data:** —

**Expected:** Sidebar drawer slide-in; backdrop overlay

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

## TC-UI-002 · Tablet · Medium · UI/UX

**Scenario:** Tablet (768px) collapsed sidebar

**Pre-Conditions:** —

**Steps:**

1. Width 768px

**Test Data:** —

**Expected:** Sidebar icons-only; hover-এ label tooltip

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

## TC-UI-003 · i18n · High · UI/UX

**Scenario:** Bengali text rendering — সব page

**Pre-Conditions:** —

**Steps:**

1. Bengali language toggle
2. প্রতিটা module visit

**Test Data:** —

**Expected:** সব page Bengali; কোন font-fallback / box character নেই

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

## TC-UI-004 · Theme · Medium · UI/UX

**Scenario:** Dark mode contrast

**Pre-Conditions:** —

**Steps:**

1. Dark theme → প্রতিটা page check

**Test Data:** —

**Expected:** Text readable; no white-on-white; button visible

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

## TC-UI-005 · A11y · Low · UI/UX

**Scenario:** Color-blind friendly status badge

**Pre-Conditions:** —

**Steps:**

1. Status badge — color + text together

**Test Data:** —

**Expected:** শুধু color দিয়ে status convey করে না (icon + text-ও আছে)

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

## TC-UI-006 · A11y · Medium · UI/UX

**Scenario:** Keyboard navigation Tab order

**Pre-Conditions:** —

**Steps:**

1. Login page → Tab keys repeatedly

**Test Data:** —

**Expected:** Logical focus order; visible outline focus ring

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

## TC-UI-007 · Toast · Low · UI/UX

**Scenario:** Toast stacking

**Pre-Conditions:** —

**Steps:**

1. ৩টা action দ্রুত (create + edit + delete)

**Test Data:** —

**Expected:** ৩টা toast stack; auto-dismiss timer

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

## TC-UI-008 · Loading · Medium · UI/UX

**Scenario:** Loading skeleton

**Pre-Conditions:** —

**Steps:**

1. F12 → Network → throttle 'Slow 3G' → page reload

**Test Data:** —

**Expected:** Skeleton placeholder; data load-এ replace; কোন blank screen নয়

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

## TC-UI-009 · Error · High · UI/UX

**Scenario:** Error boundary fallback

**Pre-Conditions:** —

**Steps:**

1. Force error (যদি dev mode trigger আছে)

**Test Data:** —

**Expected:** Friendly error fallback UI; rest of app working; reload button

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

## TC-UI-010 · i18n · Low · UI/UX

**Scenario:** Bengali numerals (যদি locale set)

**Pre-Conditions:** —

**Steps:**

1. Bengali mode-এ count display

**Test Data:** —

**Expected:** ১২৩৪ format (configurable)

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

## TC-UI-011 · Mobile · Medium · UI/UX

**Scenario:** Touch target size (mobile)

**Pre-Conditions:** —

**Steps:**

1. Mobile view → button tap

**Test Data:** —

**Expected:** Button ≥ 44x44px; tap সহজ; double-tap zoom hindrance নেই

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
