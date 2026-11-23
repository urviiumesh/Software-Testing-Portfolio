# Test plan and requirements

## 1. Purpose

Verify the simulated online voting and election management application against its visible demo behavior. Testing is limited to a single browser and local sample data.

## 2. Application modules

| Module | Functions in scope |
| --- | --- |
| Election overview | Show election name/type, open or closed status, participation summary, and navigation. |
| Voter validation | Accept a valid demo voter ID, reject invalid input, and prevent a second ballot from the same ID. |
| Ballot | Present candidates, allow one selection, validate selection, and request confirmation before submission. |
| Vote confirmation | Acknowledge a successfully submitted demo vote. |
| Results | Show candidate tally and participation consistent with accepted demo votes. |
| Demo controls | Open/close the election and reset sample state for repeatable tests. |
| Persistence | Retain the simulated election state after reload in the same browser profile. |

## 3. Requirements

### Functional requirements

| ID | Requirement |
| --- | --- |
| FR-01 | The home/overview view displays the current election state as open or closed. |
| FR-02 | A voter must provide a valid demo voter ID before a ballot can be submitted. |
| FR-03 | The voter must select exactly one candidate to submit a ballot. |
| FR-04 | A valid submission while the election is open is confirmed and increments participation and the selected candidate’s count exactly once. |
| FR-05 | A voter ID that has already submitted a ballot cannot submit another ballot. |
| FR-06 | Invalid IDs and missing candidate selections are rejected with a clear message; no tally changes. |
| FR-07 | A closed election rejects vote submission and leaves results unchanged. |
| FR-08 | Results and participation match the accepted demo votes. |
| FR-09 | Reset restores the documented initial fixture; changing the election state is possible through demo controls. |
| FR-10 | The current demo state persists across page reload in the same browser profile. |
| FR-11 | The interface clearly identifies itself as a simulation and warns against real election use. |

### Quality requirements

- Core controls have visible labels and keyboard focus styles.
- Layout remains usable at phone and desktop widths.
- Status, errors, and success feedback are readable and perceivable.
- The demo has no external network or backend dependency.

## 4. Scope

**In scope:** functional UI checks, client-side validation, state changes, result consistency, reload persistence, responsive layout, accessibility basics, and Selenium happy-path smoke coverage.

**Out of scope:** production authentication, voter registration, cryptographic ballot secrecy, server/database behavior, concurrency, fraud resistance, auditability, legal compliance, penetration testing, and actual election use.

## 5. Test approach

- **Equivalence partitioning:** valid, blank, malformed, and duplicate voter IDs; selected and unselected candidate states.
- **Boundary value analysis:** minimum usable ID input, empty/space-only input, and ballot count transitions at zero and one accepted vote.
- **Decision table:** combine election state, ID validity, duplicate status, and selection state to determine whether submission is allowed.
- **State transition:** reset → open → ballot selected → submitted → duplicate blocked; open ↔ closed transitions; reload persistence.
- **Automation:** Selenium smoke test verifies one successful voting flow and its resulting confirmation/tally.
- **Exploratory checks:** responsive layout, keyboard navigation, clear feedback, refresh behavior, and reset.

## 6. Test environment and data

- Browser: current Chrome/Chromium (record the exact version during execution).
- OS: record the test machine OS/version during execution.
- Execution mode: open `index.html` or serve the repository with `python -m http.server 8000`.
- Test data: `DEMO-001` and `DEMO-002` are pre-voted starter fixtures; `DEMO-003` through `DEMO-006` are eligible; `DEMO-007` is outside the fixture. The reset restores two starter votes and opens the election. Never enter personal or real voter data.

## 7. Entry and exit criteria

**Entry:** application opens; test fixture is at its initial state; documented demo IDs and candidates are visible; test cases are available.

**Exit:** all planned cases are executed or marked blocked; actual outcomes are recorded; deviations have defect reports; execution summary states coverage, unresolved issues, and limitations.

## 8. Risks and assumptions

The application is a browser-only prototype. Local storage can be edited or cleared, demo controls can be abused, and browser behavior varies. Results from this plan do not establish suitability for real elections. After reset, the expected baseline is two votes: one for each candidate.
