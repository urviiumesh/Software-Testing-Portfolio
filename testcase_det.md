# Test Case Details: Election Management Demo

This document is an exam-preparation guide to the project’s testing work, from planning and case design through execution, defect reporting, results, and browser automation. The application is a fictional campus election simulation. It uses synthetic voter IDs and browser-local data; it is not a real voting service.

## 1. Project and test objective

The system lets a voter enter a demo ID, choose one candidate, review and confirm a ballot, and see the resulting tally. A tester can also open or close the election and restore the starter data.

The test objective was to check that the visible demo behavior matched its requirements: eligible IDs could submit one vote while the election was open; invalid, missing, repeated, or closed-election submissions were blocked; results stayed consistent; and the demo state could be reset and retained after refresh.

### Application modules

| Module | What was tested |
|---|---|
| Election overview | Election status, participation, navigation, and demo controls |
| Voter validation | Valid, invalid, blank, and previously used IDs |
| Ballot | Candidate selection and required input |
| Confirmation | Review and final confirmation before recording a vote |
| Results | Total and candidate counts after accepted or rejected submissions |
| Election controls | Close, reopen, and reset behavior |
| Persistence | State after reloading in the same browser profile |

## 2. Test planning

### Scope

**In scope:** browser UI behavior, client-side validation, vote and tally updates, election state transitions, reset, refresh persistence, basic keyboard accessibility, responsive layouts, visible feedback, and a Selenium happy-path smoke test.

**Out of scope:** real identity verification, production authentication, ballot secrecy, cryptographic security, server or database behavior, concurrency, fraud resistance, auditability, penetration testing, legal compliance, and suitability for a real election.

### Functional requirements under test

| Requirement | Expected behavior | Main coverage |
|---|---|---|
| FR-01 | Overview indicates open or closed status. | TC-10, TC-14, TC-15 |
| FR-02 | A valid demo voter ID is required. | TC-01–TC-05, TC-08–TC-09 |
| FR-03 | Exactly one candidate must be selected. | TC-06, TC-11–TC-12 |
| FR-04 | A valid open-election vote is confirmed and counted once. | TC-01, TC-07, TC-12 |
| FR-05 | A voter cannot submit a second vote. | TC-05, TC-13 |
| FR-06 | Invalid ID or missing selection is rejected without changing totals. | TC-02–TC-06, TC-09 |
| FR-07 | A closed election blocks voting and leaves results unchanged. | TC-14 |
| FR-08 | Results and participation match accepted votes. | TC-01, TC-07, TC-12–TC-13, Selenium smoke |
| FR-09 | Reset restores fixtures; election can be opened and closed. | TC-14–TC-15, TC-17 |
| FR-10 | Changed state persists after refresh in the same browser profile. | TC-16 |
| FR-11 | The interface clearly identifies the simulation and its limits. | TC-20 |

Quality checks also covered keyboard access and focus/labels (TC-18), phone/tablet usability (TC-19), readable feedback, and absence of browser JavaScript errors (TC-20).

### Test data and baseline

- `DEMO-001` and `DEMO-002` are already-voted starter fixtures.
- `DEMO-003` through `DEMO-006` are eligible synthetic test IDs.
- `DEMO-007` is outside the configured fixture and is invalid.
- The two candidates are Maya Chen and Jordan Patel.
- Reset restores an open election with 2 votes total: 1 for each candidate.
- Tests use synthetic IDs only. Never enter personal or real voter data.

### Test environment in the recorded run

| Item | Recorded value |
|---|---|
| Operating system | Windows 11 Home Single Language, version 10.0.26200, build 26200 |
| 20-case UI suite browser | Playwright Chromium 159.0.8154.6 |
| Selenium smoke-test browser | Chrome 157.0.8103.51 |
| Application revision | `7bc3a5b` |
| Run mode | Local HTTP server at `http://127.0.0.1:8000` |
| Final execution date | 2026-11-23 |

### Entry and exit criteria

**Entry:** the app opens; the fixture is reset; candidate names and demo IDs are known; and the designed cases and expected results are available.

**Exit:** each planned case has a result or is marked blocked; actual results are recorded; any mismatch has a defect report; and the summary states coverage, open defects, and limitations.

### Risks and assumptions

The app is client-side and browser-local. Browser storage can be changed or cleared, and the demo controls are not protected. Browser differences may affect behavior. Passing these tests confirms only the observed demo behavior in the recorded environment; it does not establish election security or readiness for actual use.

## 3. Test techniques used

### Equivalence partitioning

Equivalence partitioning groups inputs expected to behave alike, then tests representative examples. Here the ID partitions were valid and unused, blank, whitespace-only, invalid/outside the fixture, and already used. Candidate selection was also divided into selected and missing. Cases TC-01–TC-06 cover these partitions.

### Boundary value analysis

Boundary value analysis checks values at or near a valid range or transition. TC-08 checked the first and last eligible fixture IDs (`DEMO-003` and `DEMO-006`); TC-09 checked the next ID outside the fixture (`DEMO-007`). TC-07 checked the tally transition from the reset baseline of 2 votes to 3 after one accepted vote. The test design treats these as fixture and count boundaries.

### Decision table testing

Decision table testing checks combinations of conditions and the action expected for each combination. For a ballot, the relevant conditions are election open, ID valid, ID already used, candidate selected, and confirmation completed.

| Rule | Election open | ID valid | Already voted | Candidate selected | Expected action |
|---|---:|---:|---:|---:|---|
| R1 | Yes | Yes | No | Yes | Accept after confirmation; increment once |
| R2 | Yes | No | No | Yes | Reject invalid ID |
| R3 | Yes | Yes | Yes | Yes | Reject duplicate |
| R4 | Yes | Yes | No | No | Reject missing selection |
| R5 | No | Yes | No | Yes | Reject because election is closed |
| R6 | Yes | Yes | No | Yes | Before confirmation, show review; record only after confirmation |

Any blocking condition prevents a vote from being recorded. A rejected attempt must not change the tally.

### State transition testing

State transition testing verifies behavior as the application moves between states. The main paths were reset/open → ballot ready → selection entered → confirmation → vote recorded → duplicate blocked; open → closed → reopened; and changed state → page reload or reset. Cases TC-10–TC-17 cover these transitions.

### Exploratory and cross-cutting checks

Keyboard navigation, visible focus, labels, responsive screen widths, feedback, refresh behavior, and the demo-only warning were checked in TC-16 and TC-18–TC-20.

## 4. Test cases designed and recorded outcomes

There are 20 documented cases. “Expected” describes the test oracle; “Recorded result” summarizes the final execution record. All 20 were marked Pass.

| Case | Technique / area | Main action and expected result | Recorded result |
|---|---|---|---|
| TC-01 | Equivalence: valid ID | With election open, submit an unused valid ID and one candidate; show confirmation and increment that candidate and total exactly once. | Pass: `DEMO-003` for Maya; total 2→3 and Maya 1→2. |
| TC-02 | Equivalence: blank ID | Leave ID blank, select a candidate, and submit; show validation and keep tally unchanged. | Pass: clear rejection; total stayed 2. |
| TC-03 | Equivalence: whitespace ID | Enter spaces only and submit; treat as invalid and record no ballot. | Pass: treated as blank; tally unchanged. |
| TC-04 | Equivalence: invalid ID | Enter `DEMO-007`; reject and keep results unchanged. | Pass: rejected; tally unchanged. |
| TC-05 | Equivalence: duplicate | Use an ID that has already voted; block the second submission and preserve results. | Pass: pre-voted `DEMO-001` was rejected. |
| TC-06 | Equivalence: no candidate | Enter a valid unused ID but select no candidate; reject and record nothing. | Pass: submission rejected; no tally change. |
| TC-07 | Count boundary | Reset to 2 starter votes, then cast one valid vote; total becomes 3 and only selected candidate increases. | Pass: total 2→3; only selected candidate incremented. |
| TC-08 | Eligible-ID boundaries | In separate reset runs, submit with first eligible `DEMO-003` and last eligible `DEMO-006`; accept each once. | Pass: both IDs accepted in separate runs. |
| TC-09 | Outside fixture boundary | Submit with `DEMO-007`, just outside eligible IDs; reject and preserve tally. | Pass: rejected; tally unchanged. |
| TC-10 | State transition | From reset/open state, open ballot; show ballot ready without recording a vote. | Pass: open status shown and ballot opened. |
| TC-11 | State transition | Enter valid ID and select a candidate; show selection, but do not change tally before submission. | Pass: selection indicated; tally unchanged before submit. |
| TC-12 | State transition / confirmation | Review the chosen candidate; cancel and check no count change; then confirm and check one vote is recorded. | Pass: cancel left tally unchanged; confirm recorded one ballot. |
| TC-13 | State / duplicate | After `DEMO-003` has voted, try it again; reject and leave total unchanged. | Pass: blocked; total stayed at 3. |
| TC-14 | State / closed election | Close election and attempt to vote; indicate closed status and disable or reject ballot submission. | Pass: controls disabled and closed-election message shown. |
| TC-15 | State / reopen | Reopen election and submit an unused valid ID; allow the vote. | Pass: voting resumed and valid ID accepted. |
| TC-16 | Persistence | Record a vote or change election status, reload in the same browser profile, and verify state remains. | Pass: vote and candidate tally remained after reload. |
| TC-17 | Reset | Reset after changes; restore baseline fixtures, two votes, and open status. | Pass: starter state and open election restored. |
| TC-18 | Keyboard/accessibility basics | Navigate and activate controls with keyboard; check logical focus and visible labels. | Pass: keyboard opened ballot; focus moved to ID then candidate; label present. |
| TC-19 | Responsive UI | Inspect at 768 px tablet and 375 × 812 phone sizes; check no overflow or unusable controls. | Pass: no horizontal overflow; ballot controls usable. |
| TC-20 | Demo notice / browser check | Confirm simulation warning is visible and inspect for JavaScript errors. | Pass: warning remained visible; no JavaScript errors reported. |

## 5. Test execution and evidence

The execution record lists a final run date of 2026-11-23 and reports **20 passed, 0 failed, and 0 blocked**. The baseline was restored before relevant tests so each case began with a known state. For example, a successful-vote case started with 2 votes; a rejected attempt was checked to ensure the total did not change; and stateful cases were reset or sequenced as stated in their preconditions.

Evidence is stored in `07_Screenshots/`:

| Evidence file | What it shows |
|---|---|
| `01-overview-open.png` | Overview, open state, starter data, and demo notice |
| `02-ballot-validation.png` | Required voter-ID validation |
| `03-vote-confirmation.png` | Successful ballot receipt |
| `04-results-updated.png` | Updated vote tally |
| `05-election-closed.png` | Closed election and blocked ballot controls |
| `06-selenium-results.png` | Results view captured by the Selenium smoke test |
| `07-mobile-overview.png`, `08-mobile-ballot.png` | Phone layout at 375 px |
| `09-tablet-ballot.png` | Tablet layout at 768 px |

The detailed execution log is in [`03_Test_Execution/README.md`](03_Test_Execution/README.md); the case design is in [`02_Test_Case_Design/README.md`](02_Test_Case_Design/README.md).

## 6. Defect reporting and defects found

### Final defect status

**No application defects were observed** in the final execution of the 20 cases and Selenium smoke test. The defect log records zero defects opened. This means no mismatch was found within the cases and environment used; it does not prove the application has no defects outside that test scope.

### Test-script issues found during preparation

The execution notes mention early assertion problems in the browser checks: one assertion compared CSS-uppercased status text as ordinary text, and another read text from a hidden results panel. The assertions were corrected to read the appropriate DOM text and the suite was rerun. These were test-script issues, not application defects, and the final run passed.

### What goes in a defect report

A useful report includes a unique ID, concise title, severity/priority, environment, related test case, preconditions, exact reproduction steps and synthetic data, expected result, actual result, reproducibility, evidence, and status. A defect is justified when actual behavior differs from the requirement or expected result. Here, no final application mismatch was recorded, so no BUG report was opened.

## 7. Test report and conclusion

| Measure | Final recorded result |
|---|---:|
| Planned cases | 20 |
| Executed | 20 |
| Passed | 20 |
| Failed | 0 |
| Blocked | 0 |
| Application defects opened | 0 |
| Selenium smoke test | Passed |

The report concludes that the demo accepted eligible votes once, rejected invalid and repeat attempts, blocked voting while closed, kept results consistent, persisted state after reload, and restored its baseline on reset. These conclusions apply to the tested client-side simulation and environment. Security, privacy, concurrency, database behavior, auditability, and legal compliance were outside scope.

## 8. Selenium automation smoke test

The checked-in Selenium script automates one core workflow. It complements the broader documented cases; it does not automate every TC-01–TC-20 check.

### Automated flow

1. Open the local app and wait for the overview.
2. Reset the demo and verify the total is 2 and the election is open.
3. Open the ballot, enter `DEMO-003`, and select Jordan Patel.
4. Submit for review; verify the confirmation names Jordan Patel.
5. Confirm; verify a receipt appears, total changes 2→3, and Jordan’s count changes 1→2.
6. Attempt another vote with `DEMO-003`; verify a duplicate error and total remains 3.
7. Open results, save `07_Screenshots/06-selenium-results.png`, print browser details, and reset the demo in cleanup.

The script uses Selenium WebDriver, Chrome options, explicit waits, selectors identified with `data-testid`, and assertions. It runs headless by default; setting `SELENIUM_HEADED=1` makes Chrome visible. `ELECTION_DEMO_URL` can override the default `http://127.0.0.1:8000`. On failure it prints a failure and exits with an error; cleanup attempts to reset the demo and close the browser.

### Run the Selenium smoke test on Windows

From the repository root, install the requirements and start the server in one PowerShell window:

```powershell
python -m pip install -r 05_Test_Automation/requirements.txt
python -m http.server 8000
```

In a second PowerShell window, run:

```powershell
python 05_Test_Automation/selenium_smoke_test.py
```

Expected output includes `PASS` messages for the confirmed vote, duplicate rejection, and updated results. The test may require Chrome/Chromium and a compatible driver or Selenium driver management. The full setup is documented in [`05_Test_Automation/README.md`](05_Test_Automation/README.md).

### Automation limits and traceability note

The execution record identifies the 20-case UI suite as running in Playwright Chromium, while the checked-in automation artifact is a Selenium smoke script. The available repository file list does not include a Playwright suite. For an exam explanation, say that the execution record reports the 20-case UI run and that the included Selenium script covers the successful-vote and duplicate-rejection smoke flow; do not say the Selenium script executes all 20 cases. The Selenium smoke test also does not provide comprehensive security, accessibility, concurrency, or server-side coverage.

## 9. Exam revision: short definitions and sample answer

### Key terms

- **Test plan:** Defines objectives, scope, approach, environment, data, risks, and entry/exit conditions.
- **Test case:** Specifies preconditions, inputs/actions, and expected results for a behavior.
- **Test execution:** Runs a case and records the actual result, pass/fail/block status, and evidence.
- **Defect report:** Documents a reproducible difference between expected and actual behavior.
- **Test summary/report:** Aggregates execution counts, coverage, defects, limitations, and conclusion.
- **Smoke test:** A short check that a core workflow works; here, a vote can be confirmed and counted and a duplicate is blocked.
- **Regression check:** Rechecking existing behavior after a change. The repeated-vote and tally checks help catch regressions in core behavior, though the project does not claim a separate comprehensive regression suite.

### Sample oral answer

“I tested a fictional browser-based election demo. I planned functional, state, persistence, responsive, and basic keyboard checks, using synthetic voter IDs. I designed 20 cases with equivalence partitioning, boundary value analysis, decision tables, and state transition testing. The recorded run passed all 20 cases with no failures or blocked cases, and the additional Selenium smoke test passed the valid vote and duplicate-vote flow. No application defects were found in the final run. Two early test assertion issues were corrected; they were not app defects. The testing was limited to the local client-side demo and does not establish real-election security or privacy.”

## 10. Source documents

This guide consolidates the project’s [test plan](01_Test_Plan/README.md), [test-case design](02_Test_Case_Design/README.md), [execution record](03_Test_Execution/README.md), [defect log](04_Defect_Reports/README.md), [Selenium instructions](05_Test_Automation/README.md), [test summary](06_Test_Reports/README.md), and screenshot checklist ([07_Screenshots/README.md](07_Screenshots/README.md)).
