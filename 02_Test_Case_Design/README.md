# Test case design

The cases below cover the application modules described in `01_Test_Plan/README.md`. Use only the synthetic voter IDs shown by the demo. Reset before cases that assume an unused voter.

## Equivalence partitioning and boundary value analysis

| Case | Technique | Input / precondition | Expected result |
| --- | --- | --- | --- |
| TC-01 | Equivalence partition: valid ID | Election open; unused valid demo ID; one candidate selected | Vote is accepted once; confirmation shown; matching candidate and participation counts increase by one. |
| TC-02 | Equivalence partition: empty ID | Election open; ID left blank; candidate selected | Submission is rejected with a validation message; tally does not change. |
| TC-03 | Equivalence partition: whitespace ID | Election open; ID contains only spaces; candidate selected | Treated as invalid; no vote is recorded. |
| TC-04 | Equivalence partition: invalid/unregistered ID | Election open; use a synthetic ID not in the displayed fixture; candidate selected | Rejected with a clear message; no tally changes. |
| TC-05 | Equivalence partition: duplicate ID | Complete TC-01 then submit again with the same ID | Second submission is blocked; results remain unchanged. |
| TC-06 | Equivalence partition: missing selection | Election open; unused valid ID; select no candidate | Submission is rejected; no vote is recorded. |
| TC-07 | Boundary: baseline-to-one additional vote | Reset to the two-vote starter tally, then submit one valid vote | Participation changes from 2 to 3; only the selected candidate's count increases by one. |
| TC-08 | Boundary: first/last eligible fixture IDs | Separately reset and submit with `DEMO-003` and `DEMO-006` | Both eligible boundary IDs are accepted once; participation increases by one in each run. |
| TC-09 | Boundary: outside fixture | Submit with `DEMO-007`, just outside the eligible range | Rejected; tally does not change. |

## Decision table

`Y` means yes and `N` means no. A rule with any blocking condition should reject the submission.

| Condition / rule | R1 | R2 | R3 | R4 | R5 | R6 |
| --- | --- | --- | --- | --- | --- | --- |
| Election open? | Y | Y | Y | Y | N | Y |
| ID valid? | Y | N | Y | Y | Y | Y |
| ID already voted? | N | N | Y | N | N | N |
| Candidate selected? | Y | Y | Y | N | Y | Y |
| Accept vote? | Y | N | N | N | N | Y* |
| Expected | Accept and update once | Reject ID | Reject duplicate | Reject missing selection | Reject closed election | Accept if confirmation step is completed |

`*` If the UI requests confirmation, acceptance occurs only after the voter confirms.

## State transition cases

| Case | Current state | Event | Expected next state |
| --- | --- | --- | --- |
| TC-10 | Initial/reset, election open | Open ballot | Ballot ready; no vote recorded. |
| TC-11 | Ballot ready | Select candidate and enter valid unused ID | Ballot ready with selection; no count change yet. |
| TC-12 | Ballot ready with valid input | Confirm submission | Vote recorded; success/receipt state shown; tally increments once. |
| TC-13 | Vote already recorded for ID | Attempt another submission with same ID | Duplicate blocked; prior result state retained. |
| TC-14 | Election open | Use demo control to close election | Election closed; ballot submission unavailable or rejected. |
| TC-15 | Election closed | Reopen through demo control | Election open; a valid unused ID may vote. |
| TC-16 | Any changed state | Reload page | Election status and recorded demo vote persist in the same browser profile. |
| TC-17 | Any changed state | Reset demo data | Baseline fixture and initial tally restored. |

## Cross-cutting checks

| Case | Check | Expected result |
| --- | --- | --- |
| TC-18 | Keyboard-only navigation | Every key action is reachable in a logical order; focus is visible; labels are announced/readable. |
| TC-19 | Responsive layouts (768 px tablet and 375 px phone) | Navigation, ballot, feedback, and results remain readable and usable without horizontal overflow or overlapping controls. |
| TC-20 | Demo notice | The simulation limitation is visible and understandable from the app. |
