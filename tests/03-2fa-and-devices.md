# 03. 2FA & Devices — Test Cases

**Module test sheet.** Total cases: **12**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-2FA-001 · Enrollment · Critical · Functional

**Scenario:** 2FA enable — QR code scan with authenticator app

**Pre-Conditions:** Logged in

**Steps:**

1. Login করুন
2. Profile menu → Security / নিরাপত্তা page
3. '2FA Enable' / 'টু-ফ্যাক্টর চালু করুন' button
4. Mobile-এ Google Authenticator / Microsoft Authenticator app খুলুন → + Add → Scan QR
5. App-এ ৬-digit code show হবে → browser-এ সেটা type করুন → Verify

**Test Data:** —

**Expected:** Success: '2FA enabled'; ১০টা recovery code screen-এ; Download / Print prompt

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

## TC-2FA-002 · Login Flow · Critical · Functional

**Scenario:** 2FA enabled → পরবর্তী login-এ TOTP চাওয়া

**Pre-Conditions:** —

**Steps:**

1. Logout করুন
2. Re-login: email + password
3. ৬-digit TOTP চাওয়া screen আসবে
4. Authenticator app থেকে current code নিয়ে type → Verify

**Test Data:** —

**Expected:** Dashboard-এ login সফল; TOTP screen pass হয়ে যাবে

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

## TC-2FA-003 · Login Flow · High · Negative

**Scenario:** ভুল TOTP code — reject

**Pre-Conditions:** —

**Steps:**

1. TOTP screen-এ ভুল ৬-digit (e.g. 000000) দিন
2. Verify

**Test Data:** —

**Expected:** Error: 'Code ভুল' / 'Invalid code'; dashboard-এ যাবে না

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

## TC-2FA-004 · Login Flow · High · Security

**Scenario:** TOTP rate-limit — ৫ ভুল attempt-এ lockout

**Pre-Conditions:** —

**Steps:**

1. ৫ বার ভুল TOTP দিন

**Test Data:** —

**Expected:** ৫ম পরে error: 'অনেকবার ভুল চেষ্টা — কিছুক্ষণ পরে আবার দেখুন' / temporary lock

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

## TC-2FA-005 · Recovery · High · Functional

**Scenario:** Recovery code দিয়ে login (phone হারালে)

**Pre-Conditions:** —

**Steps:**

1. TOTP screen → 'Use recovery code' / 'রিকভারি কোড' link
2. Enrollment-এ পাওয়া ১টা recovery code টাইপ → Submit

**Test Data:** —

**Expected:** Login সফল; same code আবার ব্যবহারে block (one-time use)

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

## TC-2FA-006 · Trusted Device · Medium · Functional

**Scenario:** 'Remember this device 30 দিন' option

**Pre-Conditions:** —

**Steps:**

1. TOTP page-এ 'Remember this device' checkbox tick → Verify

**Test Data:** —

**Expected:** Dashboard-এ login; ওই browser থেকে ৩০ দিনের জন্য আবার TOTP চাইবে না (cookie set)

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

## TC-2FA-007 · Trusted Device · Medium · Functional

**Scenario:** Trusted devices list দেখা

**Pre-Conditions:** —

**Steps:**

1. Profile → Security → 'Trusted Devices' / 'বিশ্বস্ত ডিভাইস' tab

**Test Data:** —

**Expected:** List: Device নাম, browser (Chrome/Edge), last seen তারিখ, IP, current session badge; Revoke button per row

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

## TC-2FA-008 · Trusted Device · Medium · Functional

**Scenario:** Trusted device revoke

**Pre-Conditions:** —

**Steps:**

1. Trusted devices list → একটা device-এ Revoke button click → Confirm

**Test Data:** —

**Expected:** List থেকে remove; ওই device-এ পরের login-এ আবার TOTP চাইবে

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

## TC-2FA-009 · Disable · High · Functional

**Scenario:** 2FA disable — current TOTP চাওয়া হবে

**Pre-Conditions:** —

**Steps:**

1. Profile → Security → 'Disable 2FA' / 'বন্ধ করুন' button
2. Modal-এ current TOTP code দিতে হবে → Confirm

**Test Data:** —

**Expected:** 2FA off; পরের login-এ TOTP page আর আসবে না; recovery code সব invalid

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

## TC-2FA-010 · Forced · Critical · Security

**Scenario:** super_admin role — 2FA enrollment বাধ্যতামূলক

**Pre-Conditions:** —

**Steps:**

1. super_admin role-এর নতুন user (যাকে 2FA enable করা হয়নি) login করুন

**Test Data:** —

**Expected:** Direct enrollment screen-এ যাবে; skip option নাই; QR scan compulsory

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

## TC-2FA-011 · Admin Force · High · Permission

**Scenario:** Owner — অন্য user-এর 2FA force enable

**Pre-Conditions:** —

**Steps:**

1. Owner দিয়ে login
2. Users / ব্যবহারকারী menu → একজন user → Edit / Detail
3. 'Force 2FA' / '২FA বাধ্যতামূলক' toggle on → Save

**Test Data:** —

**Expected:** ওই user-এর পরের login-এ enrollment screen আসবে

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

## TC-2FA-012 · Backup · Medium · Functional

**Scenario:** Backup recovery code download/print

**Pre-Conditions:** —

**Steps:**

1. Enrollment success page-এ Download/Print button click

**Test Data:** —

**Expected:** Codes-এর txt/pdf file download হবে; print preview সঠিক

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
