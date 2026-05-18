# 40. API Keys — Test Cases

**Module test sheet.** Total cases: **4**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-APK-001 · Generate · High · Functional

**Scenario:** Generate new API key

**Pre-Conditions:** —

**Steps:**

1. API Keys → + Generate
2. Name + scopes (read:visitors, write:students) → Save

**Test Data:** —

**Expected:** Token one-time display; warning 'won't be shown again'; copy button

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

## TC-APK-002 · List · Medium · Functional

**Scenario:** API key list

**Pre-Conditions:** —

**Steps:**

1. Page reload → key list

**Test Data:** —

**Expected:** Key prefix only (e.g. 'agk_abcd...'); created date; last used; revoke button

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

## TC-APK-003 · Revoke · High · Functional

**Scenario:** Revoke API key

**Pre-Conditions:** —

**Steps:**

1. Revoke button → Confirm

**Test Data:** —

**Expected:** List থেকে remove / inactive badge; future calls invalid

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

## TC-APK-004 · RBAC · High · Permission

**Scenario:** API key — only owner can manage

**Pre-Conditions:** —

**Steps:**

1. admin/manager → API Keys menu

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
