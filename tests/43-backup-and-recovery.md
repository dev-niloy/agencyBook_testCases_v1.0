# 43. Backup & Recovery — Test Cases

**Module test sheet.** Total cases: **5**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-BKP-001 · Manual · Critical · Functional

**Scenario:** Manual backup trigger

**Pre-Conditions:** —

**Steps:**

1. Backup menu → 'Run now' button

**Test Data:** —

**Expected:** Job queued message; ১-৫ min-এ link / download button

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

## TC-BKP-002 · Download · High · Functional

**Scenario:** Backup file download

**Pre-Conditions:** —

**Steps:**

1. Job complete → Download button

**Test Data:** —

**Expected:** ZIP file download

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

## TC-BKP-003 · History · High · Functional

**Scenario:** Backup history list

**Pre-Conditions:** —

**Steps:**

1. Backup page → history table

**Test Data:** —

**Expected:** Past backups: date, size, status, download link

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

## TC-BKP-004 · Restore · Critical · Security

**Scenario:** Restore (super_admin only)

**Pre-Conditions:** —

**Steps:**

1. Backup file → Restore button

**Test Data:** —

**Expected:** Multiple confirm modal; warning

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

## TC-BKP-005 · RBAC · High · Permission

**Scenario:** Backup — only owner/super_admin access

**Pre-Conditions:** —

**Steps:**

1. admin/manager → Backup menu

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
