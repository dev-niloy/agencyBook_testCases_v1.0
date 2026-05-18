# 36. Reviews — Test Cases

**Module test sheet.** Total cases: **5**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-REV-001 · Public · High · Functional

**Scenario:** Public feedback form open (no login)

**Pre-Conditions:** —

**Steps:**

1. Incognito browser → /feedback/agency-slug URL

**Test Data:** —

**Expected:** Form: name, rating, comment; no login prompt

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

## TC-REV-002 · Submit · High · Functional

**Scenario:** Submit feedback

**Pre-Conditions:** —

**Steps:**

1. Form fill + 5-star rating → Submit

**Test Data:** —

**Expected:** Confirmation page 'Thank you'; admin dashboard-এ entry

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

## TC-REV-003 · Spam · Medium · Security

**Scenario:** Spam protection — same IP rate limit

**Pre-Conditions:** —

**Steps:**

1. একই IP-এ ১০ review/min দ্রুত submit

**Test Data:** —

**Expected:** Rate limit error; possibly captcha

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

## TC-REV-004 · Moderate · Medium · Functional

**Scenario:** Admin moderate — hide review

**Pre-Conditions:** —

**Steps:**

1. Reviews list → একটা review → Hide button

**Test Data:** —

**Expected:** Public page-এ আর show নয়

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

## TC-REV-005 · Display · Low · UI/UX

**Scenario:** Average rating display

**Pre-Conditions:** —

**Steps:**

1. Public page top

**Test Data:** —

**Expected:** Average rating + total count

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
