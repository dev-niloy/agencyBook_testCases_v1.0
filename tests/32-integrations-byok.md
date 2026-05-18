# 32. Integrations BYOK — Test Cases

**Module test sheet.** Total cases: **10**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-INT-001 · List · High · Functional

**Scenario:** Integration list page

**Pre-Conditions:** —

**Steps:**

1. Settings → Integrations menu

**Test Data:** —

**Expected:** Cards: Anthropic, OpenAI, R2, SMTP, Stripe, Twilio etc.; status badge (Connected/Not connected/Tier-locked)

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

## TC-INT-002 · Save · Critical · Functional

**Scenario:** Save Anthropic API key

**Pre-Conditions:** —

**Steps:**

1. Anthropic card → Configure
2. API key paste → Save

**Test Data:** —

**Expected:** Toast 'Saved'; display 'sk-a...x4y2' masked; key plaintext আর show না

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

## TC-INT-003 · Test · High · Integration

**Scenario:** Test connection button

**Pre-Conditions:** —

**Steps:**

1. Saved key → 'Test Connection' button

**Test Data:** —

**Expected:** Loading → success toast 'Connected ✓' / fail toast 'Invalid key'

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

## TC-INT-004 · Test · High · Validation

**Scenario:** Wrong key save → test fails

**Pre-Conditions:** —

**Steps:**

1. Random text save → Test

**Test Data:** —

**Expected:** 401 from upstream → 'Key invalid' error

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

## TC-INT-005 · Delete · High · Functional

**Scenario:** Delete saved key

**Pre-Conditions:** —

**Steps:**

1. Delete button → Confirm

**Test Data:** —

**Expected:** Card 'Not connected'; subsequent AI use → fallback to platform (if free tier)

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

## TC-INT-006 · RBAC · Critical · Permission

**Scenario:** Only owner can write

**Pre-Conditions:** —

**Steps:**

1. admin login → Integrations menu

**Test Data:** —

**Expected:** Hidden / read-only; Save button disabled / 'Only owner' tooltip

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

## TC-INT-007 · Tier · High · Permission

**Scenario:** Tier gating — free tier blocked

**Pre-Conditions:** —

**Steps:**

1. Free agency → Stripe card → Configure

**Test Data:** —

**Expected:** Disabled with badge 'Pro plan required'; click → upsell modal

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

## TC-INT-008 · Usage · Medium · Functional

**Scenario:** Usage report tab

**Pre-Conditions:** —

**Steps:**

1. Integrations → Usage tab

**Test Data:** —

**Expected:** Per-service token count, monthly bar chart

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

## TC-INT-009 · super_admin · High · Permission

**Scenario:** super_admin view across agency

**Pre-Conditions:** —

**Steps:**

1. super_admin + agency switch → Integrations

**Test Data:** —

**Expected:** Read-only view; masked keys visible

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

## TC-INT-010 · Masked · Critical · Security

**Scenario:** Saved key — page reload still masked

**Pre-Conditions:** —

**Steps:**

1. Save key → page refresh

**Test Data:** —

**Expected:** Plaintext show না; just 'sk-a...x4y2'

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
