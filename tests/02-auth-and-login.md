# 02. Auth & Login — Test Cases

**Module test sheet.** Total cases: **23**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-AUTH-001 · Login · Critical · Functional

**Scenario:** সঠিক email + password দিয়ে login

**Pre-Conditions:** —

**Steps:**

1. Browser-এ login URL খুলুন (https://demo.agencybook.net বা localhost:5173)
2. Email field-এ valid email টাইপ করুন
3. Password field-এ সঠিক password টাইপ করুন
4. 'Login' / 'লগইন' বাটনে ক্লিক করুন

**Test Data:** `email=admin@test.com / pass=admin@123`

**Expected:** Dashboard পেজে redirect হবে; সাইডবারে module list দেখাবে; টপ-রাইট কোণে user নাম/avatar দেখাবে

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

## TC-AUTH-002 · Login · Critical · Negative

**Scenario:** ভুল password — error message দেখাবে

**Pre-Conditions:** —

**Steps:**

1. Login page-এ যান
2. Valid email টাইপ করুন
3. ভুল password টাইপ করুন
4. Login চাপুন

**Test Data:** —

**Expected:** লাল toast/error: 'Email বা password ভুল'; pages dashboard-এ যাবে না; URL /login-এই থাকবে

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

## TC-AUTH-003 · Login · High · Security

**Scenario:** অনিবন্ধিত email — error দেখাবে

**Pre-Conditions:** —

**Steps:**

1. Login page → email='nobody@xyz.com'
2. যেকোন password
3. Login চাপুন

**Test Data:** —

**Expected:** একই 'Email বা password ভুল' error (user enumeration prevention — 'user not found' আলাদা message নয়)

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

## TC-AUTH-004 · Login · Medium · Validation

**Scenario:** Email format invalid

**Pre-Conditions:** —

**Steps:**

1. Email field-এ 'notanemail' টাইপ করুন (@ ছাড়া)
2. Password দিন
3. Login চাপুন

**Test Data:** —

**Expected:** Inline validation error 'সঠিক email দিন' / browser native email validation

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

## TC-AUTH-005 · Login · Medium · Validation

**Scenario:** খালি email/password — submit blocked

**Pre-Conditions:** —

**Steps:**

1. দুটো field খালি রেখে Login button চাপুন

**Test Data:** —

**Expected:** Login button disabled থাকবে অথবা click-এ inline error 'এই field পূরণ করুন'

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

## TC-AUTH-006 · Rate Limit · Critical · Security

**Scenario:** Brute-force rate-limit — 11তম attempt block

**Pre-Conditions:** —

**Steps:**

1. একই email-এ ১০ বার ভুল password দিয়ে Login চাপুন
2. ১১তম বার আবার চেষ্টা

**Test Data:** —

**Expected:** ১১তম রিকোয়েস্টে error: 'অনেকবার চেষ্টা করেছেন — ১৫ মিনিট পরে আবার চেষ্টা করুন'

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

## TC-AUTH-007 · Audit · High · Functional

**Scenario:** Login successful → Activity Log entry তৈরি হয়

**Pre-Conditions:** —

**Steps:**

1. একটি account দিয়ে login করুন
2. সাইডবার → Activity Log / কার্যকলাপ লগ মেনু
3. Filter: action=login (যদি থাকে)

**Test Data:** —

**Expected:** নতুন entry: ইউজার নাম, action='login' / 'লগইন', সময় = এখন, IP দেখাবে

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

## TC-AUTH-008 · Logout · High · Functional

**Scenario:** Logout — session ক্লিয়ার + redirect

**Pre-Conditions:** —

**Steps:**

1. Logged in অবস্থায় টপ-রাইট profile menu-তে ক্লিক
2. 'Logout' / 'লগআউট' click

**Test Data:** —

**Expected:** Login page-এ redirect; Back button দিলে dashboard আসবে না (auto-redirect to login)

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

## TC-AUTH-009 · JWT · Critical · Security

**Scenario:** JWT cookie tamper — session invalid

**Pre-Conditions:** —

**Steps:**

1. Login করুন
2. F12 (DevTools) → Application tab → Cookies → 'agencybook_token' এর শেষ ২টা character পাল্টান
3. Page refresh (F5)

**Test Data:** —

**Expected:** Login page-এ redirect হবে; কারণ tampered token backend reject করবে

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

## TC-AUTH-010 · Cookie · High · Security

**Scenario:** Cookie httpOnly flag check (XSS protection)

**Pre-Conditions:** —

**Steps:**

1. Login করুন
2. F12 → Application → Cookies → 'agencybook_token' row inspect

**Test Data:** —

**Expected:** HttpOnly column-এ ✓ check mark; Production-এ Secure column-এও ✓; SameSite='Lax' / 'Strict'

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

## TC-AUTH-011 · Logout · High · Security

**Scenario:** Logout-এর পর Back button → still logged out

**Pre-Conditions:** —

**Steps:**

1. Logout করুন
2. Browser-এর Back button চাপুন (dashboard URL-এ যেতে চেষ্টা)

**Test Data:** —

**Expected:** Login page-এ থাকবে / redirect; পুরোনো dashboard cached দেখানো যাবে না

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

## TC-AUTH-012 · Password Reset · High · Functional

**Scenario:** Forgot password — সঠিক email দিয়ে link request

**Pre-Conditions:** —

**Steps:**

1. Login page → 'Forgot password?' / 'পাসওয়ার্ড ভুলে গেছেন' link
2. Registered email দিন → Submit

**Test Data:** —

**Expected:** Success toast: 'Reset link পাঠানো হয়েছে'; Email inbox-এ link/OTP আসবে (১-২ মিনিটে)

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

## TC-AUTH-013 · Password Reset · Medium · Security

**Scenario:** Forgot password — অনিবন্ধিত email

**Pre-Conditions:** —

**Steps:**

1. Forgot password form-এ random email='nobody@xyz.com'
2. Submit

**Test Data:** —

**Expected:** একই 'Reset link পাঠানো হয়েছে' message (security: enumeration প্রতিরোধ); inbox-এ আসলে কিছু আসবে না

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

## TC-AUTH-014 · Password Reset · Critical · Functional

**Scenario:** Password reset — সঠিক link/OTP দিয়ে নতুন pass set

**Pre-Conditions:** —

**Steps:**

1. Email link click করুন → reset page open হবে
2. নতুন password (8+ char) দিন
3. Confirm password (same)
4. Submit

**Test Data:** —

**Expected:** Success toast 'পাসওয়ার্ড পাল্টানো হয়েছে'; Login page-এ redirect; পুরোনো pass invalid; নতুন pass-এ login সফল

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

## TC-AUTH-015 · Password Reset · High · Validation

**Scenario:** Password reset — দুর্বল password reject

**Pre-Conditions:** —

**Steps:**

1. Reset page → password='123' দিন
2. Submit

**Test Data:** —

**Expected:** Inline error: 'কমপক্ষে ৮ অক্ষর' / strength meter দেখাবে; submit block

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

## TC-AUTH-016 · Password Reset · High · Validation

**Scenario:** Password reset — confirm mismatch

**Pre-Conditions:** —

**Steps:**

1. Password='Abcd@1234' দিন
2. Confirm='Abcd@5678' (different)
3. Submit

**Test Data:** —

**Expected:** Error: 'Password match হচ্ছে না' / 'পাসওয়ার্ড মিল নেই'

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

## TC-AUTH-017 · Session · Medium · Functional

**Scenario:** Multiple browser tabs share session

**Pre-Conditions:** —

**Steps:**

1. একই browser-এ ৩টা tab খুলুন → ৩টা-তেই dashboard
2. একটা tab-এ logout করুন
3. বাকি tab-এ যেকোন menu click

**Test Data:** —

**Expected:** বাকি tab-গুলো-ও login page-এ redirect (অথবা refresh-এ redirect)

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

## TC-AUTH-018 · Session · Medium · Functional

**Scenario:** Incognito + main browser — দুটো আলাদা session

**Pre-Conditions:** —

**Steps:**

1. Main window-এ user-A login
2. Incognito window-এ একই URL → user-B login

**Test Data:** —

**Expected:** দুটো session আলাদা; user-A logout করলে user-B-র ওপর প্রভাব নাই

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

## TC-AUTH-019 · Multi-tenant · High · Permission

**Scenario:** super_admin — agency switcher dropdown

**Pre-Conditions:** —

**Steps:**

1. super_admin দিয়ে login
2. Top-bar/সাইডবারে agency dropdown খুঁজুন → অন্য agency select

**Test Data:** —

**Expected:** Page reload; URL/header agency পাল্টাবে; visitor/student list ওই agency-র দেখাবে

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

## TC-AUTH-020 · Multi-tenant · High · Permission

**Scenario:** Regular user — agency switcher dropdown নেই

**Pre-Conditions:** —

**Steps:**

1. owner/admin role দিয়ে login → top-bar inspect

**Test Data:** —

**Expected:** Agency switcher dropdown visible নয়/নেই (শুধু super_admin দেখে)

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

## TC-AUTH-021 · Injection · Critical · Security

**Scenario:** SQL injection attempt in email

**Pre-Conditions:** —

**Steps:**

1. Email field-এ "' OR '1'='1" type করুন
2. যেকোন password
3. Login চাপুন

**Test Data:** —

**Expected:** Normal 'Email বা password ভুল' error; কোন SQL error / data leak / unauthorized login নয়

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

## TC-AUTH-022 · XSS · Critical · Security

**Scenario:** XSS attempt in email

**Pre-Conditions:** —

**Steps:**

1. Email field-এ '<script>alert("hack")</script>'
2. Submit

**Test Data:** —

**Expected:** Validation reject (invalid email format); কোন alert popup আসবে না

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

## TC-AUTH-023 · Redirect · Medium · Functional

**Scenario:** Auto-redirect to original page after login

**Pre-Conditions:** —

**Steps:**

1. Logged out অবস্থায় URL bar-এ /students/123 type করুন
2. Login page redirect হলে credential দিয়ে login

**Test Data:** —

**Expected:** Login-এর পর /students/123 page-এ যাবে (dashboard নয়)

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
