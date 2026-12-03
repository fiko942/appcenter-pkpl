# Modul 5 — Automated Testing

Date: 2026-12-03
SUT: AppCenter of Ziqva Labs, Member role (web)
Tool: Cypress 13.17.0
YouTube recording: https://youtu.be/pfHpduYdRd4

## Requirement basis

Modul 5 requires Cypress for web projects, at least three approved flows with traceable identifiers, one-sentence scenarios before coding, and all installation, scripting, execution, debugging, and recording completed during Pre-Lab. The Lab Session is a pure demonstration: no installation, no live script run, and no debugging. The end-to-end recording is uploaded to YouTube as unlisted, the report and recording link travel together in the workbook, and the combined submission goes to ILAB no later than H-1 before the Lab Session.

## Suite

| Flow | Scenario | Traceability | Result |
|---|---|---|---|
| AT-LOGIN-01 | Login Member rejects a wrong password and accepts valid credentials to the dashboard. | RQ-MEM-001 / FS-MEM-001 / TCond-MEM-001,002 / CI-MEM-001,002,003 | PASS |
| AT-DL-01 | Download Center lists downloads and filters them with the search keyword "Win". | RQ-MEM-006 / FS-MEM-006 / TCond-MEM-017 / CI-MEM-023,024 | PASS |
| AT-TUT-01 | Tutorial Hub lists tutorials and filters them with the search keyword "Win". | RQ-MEM-008 / FS-MEM-008 / TCond-MEM-023 / CI-MEM-030,031 | PASS |

Final execution: 6 passing, 0 failing across 3 specs. Locators use the stable `#login-email` / `#login-password` ids and search placeholders. Controlled data uses `cy.intercept` for session/catalog APIs; the suite verifies UI flows and API response contracts, while backend logic was verified in Modul 3 and Modul 4.

## Failure analysis kept as evidence

- Run 1 failed because the Cypress support entry did not import the custom commands file, so the session stub command was unavailable.
- Run 2 failed the valid-login test because a counter-based session stub returned authenticated before the login POST; the fix returns authenticated only after the login POST sets the flag.
- An Xvfb failure was traced to a full VM `/tmp` tmpfs and fixed by freeing `/tmp` and pointing `TMPDIR` at a workspace directory.

## Deliverables and status

- `Workbook_Modul-5_Automated-Testing_AppCenter.xlsx` — sheets: Identity & Environment, Scenarios & Scripts, Execution, Failure Analysis, Evidence & Link. The YouTube link is inserted in Identity & Environment and Evidence & Link.
- `Automated-Testing-Report_Modul-5_AppCenter.docx` — final report.
- `Modul5-e2e-recording.mp4` — composite end-to-end recording uploaded to YouTube.
- `Upload_iLab_Modul-5_Automated-Testing_AppCenter.zip` — rebuilt 25-entry ZIP, verified clean.
- `Catatan_Demo_Modul_5.txt` — demo cue sheet, copied into this superpowers folder with the Cypress text sources.

Remaining step: submit the ZIP/workbook to ILAB no later than H-1 before the Modul 5 Lab Session. Binary deliverables (XLSX, DOCX, MP4, ZIP, screenshots, videos) remain in the Mac Modul 5 folder and the local final build folder; this GitHub snapshot keeps the text record, cue sheet, and Cypress sources. The Cypress fixture file is not copied here because it carries test account data.
