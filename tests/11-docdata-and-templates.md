# 11. DocData & Templates — Test Cases

**Module test sheet.** Total cases: **22**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-DDT-001 · List · High · Functional

**Scenario:** ডকুমেন্ট টাইপ List page লোড হওয়া

**Pre-Conditions:** —

**Steps:**

1. Sidebar-এ 'ডকুমেন্ট টাইপ' menu click করুন
2. List page render হওয়ার অপেক্ষা করুন

**Test Data:** —

**Expected:** Table / card list দেখাবে; column header (নাম, phone, status, action), search box, filter dropdown, pagination button সব visible; loading skeleton শেষে real data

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

## TC-DDT-002 · Search · High · Functional

**Scenario:** ডকুমেন্ট টাইপ List — search by নাম/phone

**Pre-Conditions:** —

**Steps:**

1. Search box-এ keyword (প্রথম ৩-৪ অক্ষর) টাইপ করুন
2. ১ সেকেন্ড অপেক্ষা (debounce)

**Test Data:** —

**Expected:** Filtered list দেখাবে — শুধু matching row; total count update; Search clear করলে full list ফিরবে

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

## TC-DDT-003 · Pagination · Medium · Functional

**Scenario:** ডকুমেন্ট টাইপ List — pagination

**Pre-Conditions:** —

**Steps:**

1. ৫০+ row থাকলে নিচে pagination control খুঁজুন
2. 'Next' / page 2 click
3. শেষ page-এ 'Next' চাপুন

**Test Data:** —

**Expected:** Page change-এ data refresh; per page ১০-৫০ row default; শেষ page-এ Next disabled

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

## TC-DDT-004 · Filter · High · Functional

**Scenario:** ডকুমেন্ট টাইপ List — filter dropdown

**Pre-Conditions:** —

**Steps:**

1. Status / Branch / Category dropdown click → একটা option select
2. List update দেখুন

**Test Data:** —

**Expected:** Filtered রেকর্ড দেখাবে; URL-এ ?status=X যুক্ত (যদি implemented); page=1-এ ফিরবে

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

## TC-DDT-005 · Create · Critical · Functional

**Scenario:** নতুন ডকুমেন্ট টাইপ create — সব valid field

**Pre-Conditions:** —

**Steps:**

1. টপ-রাইট '+ Add' / '+ যোগ করুন' button click
2. Modal/form খুলবে — সব required field পূরণ করুন
3. 'Save' / 'সংরক্ষণ' button click

**Test Data:** `required: name, code`

**Expected:** Success toast (সবুজ): 'সফলভাবে যোগ হয়েছে'; modal বন্ধ; list-এ নতুন row top-এ; auto-generated display ID (e.g. AGY-VIS-00042)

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

## TC-DDT-006 · Create · High · Validation

**Scenario:** নতুন ডকুমেন্ট টাইপ create — required field খালি

**Pre-Conditions:** —

**Steps:**

1. + Add → form খুলে কোন একটা required field খালি রেখে অন্যগুলো পূরণ করুন
2. Save চাপুন

**Test Data:** —

**Expected:** Frontend inline error: red border + 'এই field পূরণ করুন'; Save block; modal বন্ধ হবে না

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

## TC-DDT-007 · Create · High · Validation

**Scenario:** নতুন ডকুমেন্ট টাইপ create — invalid format (phone/email)

**Pre-Conditions:** —

**Steps:**

1. + Add → phone='abc123', email='not-an-email' দিন
2. Save

**Test Data:** —

**Expected:** Inline validation error per field: 'সঠিক phone দিন' / 'সঠিক email দিন'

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

## TC-DDT-008 · Update · Critical · Functional

**Scenario:** ডকুমেন্ট টাইপ edit — existing record update

**Pre-Conditions:** —

**Steps:**

1. List-এ একটি row-র Edit icon (pencil) ক্লিক
2. Modal খুলবে — কিছু field পাল্টান
3. Save

**Test Data:** —

**Expected:** Toast: 'আপডেট সফল'; modal close; list-এ পরিবর্তিত value reflect করে; row reorder (if updated_at sort)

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

## TC-DDT-009 · Concurrency · High · Edge Case

**Scenario:** ডকুমেন্ট টাইপ edit — concurrent update warning

**Pre-Conditions:** —

**Steps:**

1. দুইটা browser tab-এ একই record open করুন
2. Tab-A-তে field পাল্টে Save
3. Tab-B-তে অন্য field পাল্টে Save

**Test Data:** —

**Expected:** Tab-B-তে warning toast: 'অন্য কেউ update করেছে — refresh করুন' (optimistic lock); data overwrite হবে না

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

## TC-DDT-010 · Detail · High · Functional

**Scenario:** ডকুমেন্ট টাইপ detail page open

**Pre-Conditions:** —

**Steps:**

1. List-এ row name/title click করুন (অথবা View icon)

**Test Data:** —

**Expected:** Detail page render — সব field display; related sub-tabs (history/documents/communications) visible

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

## TC-DDT-011 · Delete · High · Functional

**Scenario:** ডকুমেন্ট টাইপ soft delete

**Pre-Conditions:** —

**Steps:**

1. Edit মোডে / Detail page-এ Delete button (red) click
2. Confirm modal-এ 'হ্যাঁ' / 'Yes'

**Test Data:** —

**Expected:** Toast: 'মুছে ফেলা হয়েছে'; row main list থেকে hide; Trash bin / 'মুছে ফেলা' tab-এ visible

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

## TC-DDT-012 · Restore · Medium · Functional

**Scenario:** Deleted ডকুমেন্ট টাইপ restore

**Pre-Conditions:** —

**Steps:**

1. Trash bin tab-এ যান (যদি UI আছে)
2. একটা deleted row-তে Restore button click

**Test Data:** —

**Expected:** Row main list-এ ফিরবে; trash থেকে hide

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

## TC-DDT-013 · Multi-tenant · Critical · Security

**Scenario:** ডকুমেন্ট টাইপ create — অন্য agency দেখতে পাবে না

**Pre-Conditions:** —

**Steps:**

1. agency-A user দিয়ে নতুন record create
2. Logout → agency-B user-এ login
3. একই module list

**Test Data:** —

**Expected:** agency-A-র নতুন record agency-B-র list-এ দেখাবে না (multi-tenant isolation)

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

## TC-DDT-014 · Cache · Medium · Performance

**Scenario:** ডকুমেন্ট টাইপ list — create-এর পর instant refresh

**Pre-Conditions:** —

**Steps:**

1. List page open
2. + Add → record create

**Test Data:** —

**Expected:** Save-এর পর modal বন্ধ + list-এ নতুন row instant দেখাবে (manual refresh ছাড়াই)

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

## TC-DDT-015 · XSS · Critical · Security

**Scenario:** ডকুমেন্ট টাইপ XSS in input field

**Pre-Conditions:** —

**Steps:**

1. Create form-এ name='<img src=x onerror=alert(1)>' টাইপ
2. Save

**Test Data:** —

**Expected:** Save হবে; কিন্তু list/detail-এ render-এ literal text দেখাবে; কোন alert popup আসবে না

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

## TC-DDT-016 · Export · Low · Functional

**Scenario:** ডকুমেন্ট টাইপ export to Excel/CSV (যদি button আছে)

**Pre-Conditions:** —

**Steps:**

1. List page-এ Export / Download button খুঁজুন → click

**Test Data:** —

**Expected:** Excel/CSV file download; current filter অনুযায়ী data; Bengali text UTF-8 ঠিকঠাক open হবে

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

## TC-DDT-017 · Bulk · Medium · Functional

**Scenario:** ডকুমেন্ট টাইপ bulk action (যদি multi-select আছে)

**Pre-Conditions:** —

**Steps:**

1. List-এ একাধিক row checkbox tick
2. Top-এ 'Bulk action' menu → Delete / Change status
3. Confirm

**Test Data:** —

**Expected:** সব selected row update; partial fail হলে per-row report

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

## TC-DDT-018 · Mobile · Medium · UI/UX

**Scenario:** ডকুমেন্ট টাইপ mobile responsive view

**Pre-Conditions:** —

**Steps:**

1. F12 → Toggle Device Toolbar (Ctrl+Shift+M) → 'iPhone SE' (375px) select
2. Page reload

**Test Data:** —

**Expected:** Layout mobile-friendly: card view বা horizontal-scrollable table; sidebar collapse → hamburger menu; action button accessible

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

## TC-DDT-019 · Sort · Low · UI/UX

**Scenario:** ডকুমেন্ট টাইপ sort by column header

**Pre-Conditions:** —

**Steps:**

1. List header (যেমন 'নাম', 'তারিখ') click

**Test Data:** —

**Expected:** Column sort ascending; আবার click → descending; sort indicator (▲▼) দেখাবে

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

## TC-DDT-020 · Empty · Low · UI/UX

**Scenario:** ডকুমেন্ট টাইপ empty state (নতুন agency)

**Pre-Conditions:** —

**Steps:**

1. একদম খালি list (কোন record নাই) page open

**Test Data:** —

**Expected:** Empty state illustration + message: 'এখনো কোন {name_bn} যোগ করা হয়নি' + '+ Add' suggest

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

## TC-DDT-021 · Template · High · Functional

**Scenario:** Template — required fields define

**Pre-Conditions:** —

**Steps:**

1. Template detail → Fields tab → + Add field (name, type, required)
2. Save

**Test Data:** —

**Expected:** Field list-এ entry; submission checklist-এ এই field দেখাবে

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

## TC-DDT-022 · DocGen · High · Integration

**Scenario:** PDF template generate (DocGen)

**Pre-Conditions:** —

**Steps:**

1. Template → 'Generate for student' → student select → Generate

**Test Data:** —

**Expected:** Variable fill করে PDF download; Documents-এ entry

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
