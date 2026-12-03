# Modul 4 — White-Box Repair and Report

Date: 2026-12-03
SUT: AppCenter of Ziqva Labs, Member role
Repository: https://github.com/fiko942/appcenter-pkpl
Branch: https://github.com/fiko942/appcenter-pkpl/tree/testing
GitHub Issue: https://github.com/fiko942/appcenter-pkpl/issues/2

## Demo correction handled

The makeup demo notes required a separate testing branch, one commit per test case, two test methods, and coverage of the 8 features submitted in Modul 1. The Modul 4 PDF supports the separate `testing` branch and the two methods (Statement Testing and Branch Testing). The one-test-case-per-commit granularity is stricter than the PDF and was followed as a demo correction, not claimed as a PDF rule.

The defensible 8-feature basis is Test Plan Modul 1 rev. 1.1: Login Member; Register Member; Forgot Password; Order & Checkout Produk; Manajemen Lisensi & Rebind HWID; Software Download Center; Portal Afiliasi & Payout; Manajemen Profil Pengguna. Tutorial Hub is the Modul 2 substitution for feature 8 and was not mixed into the Modul 4 basis.

## Repair result

- Branch `testing` was created from `reborn`.
- 32 white-box test cases were implemented under `scripts/modul4/cases`, one file and one commit per test case: Login 5, Register 4, Forgot Password 4, Order & Checkout 4, License/HWID 5, Download Center 3, Affiliate/Payout 4, Profile 3.
- Methods reported: Statement Testing and Branch Testing.
- Test doubles used: Mock/Stub Prisma delegates, Stub rate limiter, Stub email service, Stub GoQRIS config, Stub download/SFTP services.
- All 32 cases passed in VM execution. The VM run used `ts-node --transpile-only` with a VM-only generated-Prisma stub because the real generated Prisma client is gitignored/absent in the clone and `prisma generate` failed on the VM network; the exercised Prisma delegates were mocked, so the controller logic under test was the SUT code.
- Coverage is calculated against the selected-unit statement/branch inventory, not the whole MemberController.

## Deliverables

- `After-Lab_Modul-4_White-Box_AppCenter_Member.docx` — final template-based report with code screenshot, terminal screenshot, 8-feature coverage summary, test doubles, Issue #2, Appendix A commit links, and Appendix B verification note.
- `Upload_iLab_White-Box_AppCenter_Member.zip` — rebuilt 71-entry ZIP, verified clean.
- `coverage-matrix-modul-4.md` — copied into this superpowers folder.
- The DOCX and ZIP binaries remain in the Mac Modul 4 folder and the local final build folder; this GitHub snapshot keeps the text record and coverage matrix.
