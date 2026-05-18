# 25. Accounts — Test Cases

**Module test sheet.** Total cases: **10**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-ACC-001 · Payment · Critical · Functional

**Scenario:** Payment receive entry

**Pre-Conditions:** —

**Steps:**

1. Accounts → + Payment
2. Student dropdown, Amount, Method (Cash/bKash/Bank), Date → Save

**Test Data:** —

**Expected:** Toast; list-এ entry; student fee balance update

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

## TC-ACC-002 · Receipt · High · Integration

**Scenario:** Payment receipt PDF

**Pre-Conditions:** —

**Steps:**

1. Payment row → 'Print Receipt' button

**Test Data:** —

**Expected:** PDF: agency header, student, amount, signature; BDT currency format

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

## TC-ACC-003 · Expense · High · Functional

**Scenario:** Expense entry

**Pre-Conditions:** —

**Steps:**

1. Expenses tab → + Add
2. Category, Amount, Vendor, Date → Save

**Test Data:** —

**Expected:** Entry visible; total expense update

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

## TC-ACC-004 · Report · High · Functional

**Scenario:** P&L report

**Pre-Conditions:** —

**Steps:**

1. Reports menu → P&L → date range pick → Run

**Test Data:** —

**Expected:** Total Income, Expense, Net display; chart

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

## TC-ACC-005 · Currency · Medium · Edge Case

**Scenario:** Payment in different currency

**Pre-Conditions:** —

**Steps:**

1. Payment entry → currency dropdown → JPY → Amount 50000

**Test Data:** —

**Expected:** Currency conversion to BDT; dual display (JPY + BDT)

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

## TC-ACC-006 · Refund · Medium · Functional

**Scenario:** Payment refund

**Pre-Conditions:** —

**Steps:**

1. Payment row → 'Refund' button → reason → Confirm

**Test Data:** —

**Expected:** Negative entry; balance adjust; activity log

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

## TC-ACC-007 · Report · High · Functional

**Scenario:** Outstanding fee report

**Pre-Conditions:** —

**Steps:**

1. Reports → Outstanding

**Test Data:** —

**Expected:** Per-student pending dues + aging buckets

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

## TC-ACC-008 · XSS · High · Security

**Scenario:** Notes XSS attempt

**Pre-Conditions:** —

**Steps:**

1. Payment notes='<script>alert(1)</script>' input → Save

**Test Data:** —

**Expected:** Save হবে; render-এ literal text; কোন alert popup না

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

## TC-ACC-009 · Chart · Low · UI/UX

**Scenario:** Expense category pie chart

**Pre-Conditions:** —

**Steps:**

1. Reports → Expense by Category

**Test Data:** —

**Expected:** Pie chart; click slice → detail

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

## TC-ACC-010 · Historic · High · Permission

**Scenario:** Past payment edit (admin only)

**Pre-Conditions:** —

**Steps:**

1. ৩০+ দিন আগের payment edit চেষ্টা

**Test Data:** —

**Expected:** Admin allow; non-admin button disable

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
