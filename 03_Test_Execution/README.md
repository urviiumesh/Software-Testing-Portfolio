# Test execution record

**Final run date:** 2026-11-23

**Outcome:** 20 planned cases passed; 0 failed; 0 blocked.

## Environment

| Item | Observed value |
| --- | --- |
| Operating system | Microsoft Windows 11 Home Single Language, version 10.0.26200 (build 26200) |
| Browser for 20-case UI suite | Playwright Chromium 159.0.8154.6 |
| Browser for Selenium smoke test | Chrome 157.0.8103.51 |
| App revision under test | `7bc3a5b` |
| Run mode | Local HTTP server, `http://127.0.0.1:8000` |
| Baseline after reset | Election open; 2 votes total (Maya Chen: 1, Jordan Patel: 1); 6 fixture IDs |
| Test data | Synthetic IDs only: DEMO-001–006; DEMO-007 invalid |

## Case results

| Case | Result | Actual result / evidence | Defect |
| --- | --- | --- | --- |
| TC-01 | Pass | DEMO-003 submitted for Maya; confirmation/receipt shown; total became 3 and Maya became 2. See `03-vote-confirmation.png` and `04-results-updated.png`. | — |
| TC-02 | Pass | Blank ID rejected with a clear message; tally stayed at 2. See `02-ballot-validation.png`. | — |
| TC-03 | Pass | Spaces-only ID treated as blank; no ballot recorded; tally stayed at 2. | — |
| TC-04 | Pass | DEMO-007 rejected as outside the fixtures; tally stayed at 2. | — |
| TC-05 | Pass | Pre-voted DEMO-001 rejected as duplicate; tally stayed at 2. | — |
| TC-06 | Pass | DEMO-003 without a candidate selection rejected; tally stayed at 2. | — |
| TC-07 | Pass | One valid vote moved the starter total from 2 to 3 and incremented only the selected candidate. | — |
| TC-08 | Pass | DEMO-003 and DEMO-006 each accepted as the first/last eligible fixture ID in separate reset runs. | — |
| TC-09 | Pass | DEMO-007, just outside the eligible range, rejected; tally unchanged. | — |
| TC-10 | Pass | Open election status shown and ballot opened. | — |
| TC-11 | Pass | Valid ID and selection did not change the tally before submit; selected choice was indicated. | — |
| TC-12 | Pass | Review dialog showed the selected candidate; cancel left the tally unchanged; confirm recorded one ballot. | — |
| TC-13 | Pass | Reusing DEMO-003 after a successful vote was rejected; total stayed at 3. | — |
| TC-14 | Pass | Closed state shown; candidate choices and submit control disabled; closed-election message displayed. See `05-election-closed.png`. | — |
| TC-15 | Pass | Reopening restored voting; unused DEMO-003 accepted and tally updated. | — |
| TC-16 | Pass | Accepted vote and candidate tally remained after page reload in the same browser context. | — |
| TC-17 | Pass | Reset restored the two starter votes and reopened the election. | — |
| TC-18 | Pass | Keyboard activation opened the ballot, focus moved to the voter ID and then to the first candidate; ID label was present. | — |
| TC-19 | Pass | At 768 px tablet and 375 × 812 phone widths, no horizontal overflow; ballot controls remained visible and usable. See `09-tablet-ballot.png`, `07-mobile-overview.png`, and `08-mobile-ballot.png`. | — |
| TC-20 | Pass | Demo-only limitation remained visible; browser reported no JavaScript errors. | — |

## Additional automation activity

The Selenium smoke test passed: it reset the fixture, confirmed a vote for Jordan Patel, verified the total moved from 2 to 3 and the candidate count from 1 to 2, then confirmed a repeat DEMO-003 attempt was blocked without changing the total. Chrome reported version 157.0.8103.51. The script captured `06-selenium-results.png` and reset the app afterward.

## Run notes

The first draft of the browser assertions compared CSS uppercased status labels as plain text and read Selenium text from a hidden results panel. I changed the assertions to read the underlying DOM text and reran the suite. These were test-script assertion issues, not application defects; the final 20-case run passed.
