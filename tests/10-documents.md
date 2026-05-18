# 10. Documents — Test Cases

**Module test sheet.** Total cases: **13**  
Env: `https://demo.agencybook.net`  

How to fill: run the steps, set **Status** to one of `PASS` / `FAIL` / `BLOCKED` / `RETEST` (leave `PENDING` until run). On FAIL add Severity + Bug ID. Do not change TC ID / Scenario / Steps / Expected — those come from the XLSX source.

---

## TC-DOC-001 · Upload · Critical · Functional

**Scenario:** File upload — small PDF (<5MB)

**Pre-Conditions:** —

**Steps:**

1. Documents page → Upload button click
2. PDF file pick (4MB)
3. Upload

**Test Data:** —

**Expected:** Progress bar; success toast; list-এ নতুন row top-এ; thumbnail preview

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

## TC-DOC-002 · Upload · High · Validation

**Scenario:** File upload — large file (>50MB) reject

**Pre-Conditions:** —

**Steps:**

1. Upload button → 60MB file pick

**Test Data:** —

**Expected:** Error toast: 'File too large — সর্বোচ্চ 50MB allowed'; upload start হবে না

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

## TC-DOC-003 · Upload · Critical · Security

**Scenario:** File upload — unsupported file (.exe)

**Pre-Conditions:** —

**Steps:**

1. Upload → .exe file pick

**Test Data:** —

**Expected:** Error: 'এই file type allowed না'; rejected before upload starts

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

## TC-DOC-004 · Upload · Low · UI/UX

**Scenario:** Drag-and-drop upload (যদি support)

**Pre-Conditions:** —

**Steps:**

1. File explorer থেকে PDF drag করে upload zone-এ drop

**Test Data:** —

**Expected:** Upload trigger; same as button-click flow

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

## TC-DOC-005 · OCR · High · Integration

**Scenario:** OCR — passport scan auto-extract

**Pre-Conditions:** —

**Steps:**

1. Passport scan PDF upload → 'OCR run' button (যদি UI-তে আছে) ক্লিক

**Test Data:** —

**Expected:** Loading spinner; ৫-১০ sec পরে passport_no, name, dob, expiry pre-filled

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

## TC-DOC-006 · Verify · Medium · Functional

**Scenario:** Document verify (admin button)

**Pre-Conditions:** —

**Steps:**

1. Uploaded doc → 'Verify' / 'যাচাই করুন' button click

**Test Data:** —

**Expected:** Status badge='Verified'; verifier name + date noted; non-admin button hide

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

## TC-DOC-007 · Download · High · Functional

**Scenario:** Document download — single click

**Pre-Conditions:** —

**Steps:**

1. List-এ Download icon click

**Test Data:** —

**Expected:** File browser-এ download; original filename preserve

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

## TC-DOC-008 · Multi-tenant · Critical · Security

**Scenario:** Document download — অন্য agency-র URL

**Pre-Conditions:** —

**Steps:**

1. agency-A document URL copy
2. Logout → agency-B login → URL paste

**Test Data:** —

**Expected:** 404 / 'Permission নাই' page; কোন file download হবে না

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

## TC-DOC-009 · Delete · High · Functional

**Scenario:** Document soft delete

**Pre-Conditions:** —

**Steps:**

1. Document row → Delete button → Confirm

**Test Data:** —

**Expected:** List থেকে hide; trash bin-এ visible; restore সম্ভব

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

## TC-DOC-010 · i18n · Medium · Edge Case

**Scenario:** Filename Bengali support

**Pre-Conditions:** —

**Steps:**

1. 'বাংলা পাসপোর্ট.pdf' file upload

**Test Data:** —

**Expected:** Filename DB-তে UTF-8; download-এ original Bengali name preserve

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

## TC-DOC-011 · Filter · Medium · Functional

**Scenario:** Document type filter

**Pre-Conditions:** —

**Steps:**

1. Filter dropdown → type='passport'

**Test Data:** —

**Expected:** শুধু passport document দেখাবে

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

## TC-DOC-012 · Link · Low · UI/UX

**Scenario:** Document linked entity navigation

**Pre-Conditions:** —

**Steps:**

1. Document detail → linked student name click

**Test Data:** —

**Expected:** Student profile page open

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

## TC-DOC-013 · Bulk · Medium · Functional

**Scenario:** Multiple file upload (batch)

**Pre-Conditions:** —

**Steps:**

1. Upload modal → multi-select ৫টা PDF
2. Upload all

**Test Data:** —

**Expected:** Per-file progress; partial fail report; list-এ ৫টা row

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
