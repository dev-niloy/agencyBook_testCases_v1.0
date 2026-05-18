# 06. Students — Test Cases

**Module test sheet.** Total cases: **34**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-STD-001 · List · High · Functional

**Scenario:** ছাত্র List page লোড হওয়া

**Pre-Conditions:** —

**Steps:**

1. Sidebar-এ 'ছাত্র' menu click করুন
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

## TC-STD-002 · Search · High · Functional

**Scenario:** ছাত্র List — search by নাম/phone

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

## TC-STD-003 · Pagination · Medium · Functional

**Scenario:** ছাত্র List — pagination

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

## TC-STD-004 · Filter · High · Functional

**Scenario:** ছাত্র List — filter dropdown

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

## TC-STD-005 · Create · Critical · Functional

**Scenario:** নতুন ছাত্র create — সব valid field

**Pre-Conditions:** —

**Steps:**

1. টপ-রাইট '+ Add' / '+ যোগ করুন' button click
2. Modal/form খুলবে — সব required field পূরণ করুন
3. 'Save' / 'সংরক্ষণ' button click

**Test Data:** `required: name, phone, passport_no`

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

## TC-STD-006 · Create · High · Validation

**Scenario:** নতুন ছাত্র create — required field খালি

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

## TC-STD-007 · Create · High · Validation

**Scenario:** নতুন ছাত্র create — invalid format (phone/email)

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

## TC-STD-008 · Update · Critical · Functional

**Scenario:** ছাত্র edit — existing record update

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

## TC-STD-009 · Concurrency · High · Edge Case

**Scenario:** ছাত্র edit — concurrent update warning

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

## TC-STD-010 · Detail · High · Functional

**Scenario:** ছাত্র detail page open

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

## TC-STD-011 · Delete · High · Functional

**Scenario:** ছাত্র soft delete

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

## TC-STD-012 · Restore · Medium · Functional

**Scenario:** Deleted ছাত্র restore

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

## TC-STD-013 · Encryption · Critical · Security

**Scenario:** ছাত্র sensitive field display (Network response check)

**Pre-Conditions:** —

**Steps:**

1. List page → F12 → Network tab open রাখুন
2. List API call response → JSON inspect
3. phone field value দেখুন

**Test Data:** `sensitive: phone, guardian_phone, passport_no, address, nid`

**Expected:** Response-এ plaintext দেখাবে (decrypted); 'enc::xxx' format leak হবে না (auto-decrypt by backend)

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

## TC-STD-014 · Multi-tenant · Critical · Security

**Scenario:** ছাত্র create — অন্য agency দেখতে পাবে না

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

## TC-STD-015 · Cache · Medium · Performance

**Scenario:** ছাত্র list — create-এর পর instant refresh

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

## TC-STD-016 · XSS · Critical · Security

**Scenario:** ছাত্র XSS in input field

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

## TC-STD-017 · Export · Low · Functional

**Scenario:** ছাত্র export to Excel/CSV (যদি button আছে)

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

## TC-STD-018 · Bulk · Medium · Functional

**Scenario:** ছাত্র bulk action (যদি multi-select আছে)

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

## TC-STD-019 · Mobile · Medium · UI/UX

**Scenario:** ছাত্র mobile responsive view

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

## TC-STD-020 · Sort · Low · UI/UX

**Scenario:** ছাত্র sort by column header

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

## TC-STD-021 · Empty · Low · UI/UX

**Scenario:** ছাত্র empty state (নতুন agency)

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

## TC-STD-022 · Education · High · Functional

**Scenario:** Student Education tab — SSC/HSC info add

**Pre-Conditions:** —

**Steps:**

1. Student detail open → 'Education' tab
2. + Add Education → board, year, GPA, subject
3. Save

**Test Data:** —

**Expected:** List-এ entry; year-wise sort; Edit/Delete কাজ করবে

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

## TC-STD-023 · JP Exams · High · Functional

**Scenario:** Student JP Exams tab — JLPT N5 add

**Pre-Conditions:** —

**Steps:**

1. JP Exams tab → + Add
2. Exam type='JLPT', level='N5', score='120', date pick
3. Save

**Test Data:** —

**Expected:** Entry visible; level dropdown শুধু N5-N1; score 0-180 range validation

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

## TC-STD-024 · Family · Medium · Functional

**Scenario:** Student Family tab — guardian info

**Pre-Conditions:** —

**Steps:**

1. Family tab → father/mother → name, occupation, monthly income
2. Save

**Test Data:** —

**Expected:** Entry visible; sensitive field display (income) masked or full visible per UI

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

## TC-STD-025 · Sponsor · High · Functional

**Scenario:** Student Sponsor + bank balance

**Pre-Conditions:** —

**Steps:**

1. Sponsors tab → + Add → sponsor নাম, relation, NID, bank balance
2. সেই sponsor row → 'Add Bank' → bank নাম, account নাম্বার

**Test Data:** —

**Expected:** Sponsor row visible; expand করলে bank list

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

## TC-STD-026 · Fees · High · Integration

**Scenario:** Student Fees — installment add

**Pre-Conditions:** —

**Steps:**

1. Fees tab → 'Add Fee' → amount, description, due date
2. Save
3. Same fee row → 'Mark Paid' / 'পরিশোধিত' click → payment method select

**Test Data:** —

**Expected:** Fee row added; paid status update; Accounts module-এও payment entry visible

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

## TC-STD-027 · Import · Medium · Functional

**Scenario:** Student bulk import — Excel template download

**Pre-Conditions:** —

**Steps:**

1. Sidebar → Onboarding/Import / Data Import menu
2. 'Download template' button click

**Test Data:** —

**Expected:** Excel template download; column header Bengali+English; sample row included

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

## TC-STD-028 · Import · High · Functional

**Scenario:** Student bulk import — file upload + preview

**Pre-Conditions:** —

**Steps:**

1. Import wizard → ৫০ row Excel upload
2. Preview screen check করুন

**Test Data:** —

**Expected:** Preview table-এ ৫০ row; column mapping; valid/invalid count display; 'Commit' button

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

## TC-STD-029 · Import · High · Validation

**Scenario:** Student bulk import — duplicate phone reject in preview

**Pre-Conditions:** —

**Steps:**

1. Excel-এ existing phone নাম্বার দিন
2. Upload + preview

**Test Data:** —

**Expected:** Duplicate row red highlight; reason 'duplicate phone'; commit-এ skip বা warning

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

## TC-STD-030 · AI · Medium · Integration

**Scenario:** AI portal — auto-resume generate

**Pre-Conditions:** —

**Steps:**

1. Student detail → 'AI Portal' / 'Resume' tab
2. 'Generate Resume' button

**Test Data:** —

**Expected:** Loading spinner; ৫-১০ সেকেন্ডে resume content; Markdown / PDF preview; Download button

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

## TC-STD-031 · Match · Medium · Integration

**Scenario:** Student → School Match recommendation

**Pre-Conditions:** —

**Steps:**

1. Student detail → 'Find Matching Schools' button (যদি থাকে)

**Test Data:** —

**Expected:** Ranked school list; match score; budget + JP level + program fit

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

## TC-STD-032 · Uniqueness · High · Validation

**Scenario:** Duplicate passport_no — second create reject

**Pre-Conditions:** —

**Steps:**

1. একটা student create করুন passport_no='AB12345'
2. আরেকটা student-এ একই passport দিয়ে create চেষ্টা

**Test Data:** —

**Expected:** Error toast: 'এই passport নাম্বার ইতিমধ্যে আছে'; create block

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

## TC-STD-033 · Progress · Low · UI/UX

**Scenario:** Student profile completeness indicator

**Pre-Conditions:** —

**Steps:**

1. Student detail page top-এ progress bar / completeness %

**Test Data:** —

**Expected:** Education + Family + Sponsor + Documents tab fill-এর সাথে % বাড়বে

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

## TC-STD-034 · Photo · Medium · Functional

**Scenario:** Student photo upload

**Pre-Conditions:** —

**Steps:**

1. Student detail → photo placeholder click → file pick → upload

**Test Data:** —

**Expected:** Image preview; thumbnail list-এ; resize ঠিক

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
