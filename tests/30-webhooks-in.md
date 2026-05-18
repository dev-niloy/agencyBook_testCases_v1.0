# 30. Webhooks (in) — Test Cases

**Module test sheet.** Total cases: **3**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-WHI-001 · Display · High · Functional

**Scenario:** Webhook URL display

**Pre-Conditions:** —

**Steps:**

1. Settings/Webhooks page

**Test Data:** —

**Expected:** Per-event webhook URL with secret; copy button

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

## TC-WHI-002 · Log · High · Functional

**Scenario:** Webhook log table — incoming requests

**Pre-Conditions:** —

**Steps:**

1. Webhooks page → Logs tab

**Test Data:** —

**Expected:** Past requests: time, source IP, status code, body preview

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

## TC-WHI-003 · Secret · Medium · Security

**Scenario:** Webhook secret regenerate

**Pre-Conditions:** —

**Steps:**

1. 'Regenerate secret' button → Confirm

**Test Data:** —

**Expected:** নতুন secret display; পুরোনো invalid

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
