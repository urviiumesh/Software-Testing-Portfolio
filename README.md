# Software Testing Portfolio

> **Student details (complete before submission)**
>
> - Student name(s): Urvi Umesh, Vidit Kaushik
> - Roll number(s): 1MS23IS137, 1MS23IS147
> - Class / division: 7th sem, 'C'
> - Team number: 29
> - Faculty member: Dr. Pushpalatha M N
> - Institution: Ramaiah Institute of Technology

**Subject:** Software Testing  
**Project:** Online Voting and Election Management System (browser-only demonstration)

## Project description

This repository documents software testing work for a small, fictional campus election demo. A voter can enter a demo voter ID, select a candidate, submit a ballot, and view a confirmation. A results screen shows the simulated tally. Demo controls let the tester open or close the election and reset local sample data.

The interface runs in a browser and stores sample state locally. It is intended for learning and demonstration only; it does not authenticate voters, protect ballot secrecy, or provide the integrity and availability guarantees required for a real election.

The starter fixture contains two recorded ballots (`DEMO-001` and `DEMO-002`) and four eligible test IDs (`DEMO-003` through `DEMO-006`). Reset restores that baseline. `DEMO-007` is an invalid test ID.

## Objectives

- Identify the application’s modules, features, and testable requirements.
- Apply equivalence partitioning, boundary value analysis, decision table testing, and state transition testing.
- Execute documented cases and record observed results.
- Record defects with reproducible steps and impact.
- Summarize test coverage and limitations.
- Demonstrate a browser automation activity with Selenium.
- Maintain a clear repository history as deliverables are developed.

## Application and scope

**Selected application:** Online Voting and Election Management System.

The demo covers election status, demo voter ID validation, ballot selection and submission, duplicate-vote prevention, confirmation, results, and reset/open-close test controls. Test cases and acceptance criteria are in [`01_Test_Plan/`](01_Test_Plan/README.md) and [`02_Test_Case_Design/`](02_Test_Case_Design/README.md).

## Repository contents

- [`index.html`](index.html) — runnable browser demo.
- [`README_STEP_BY_STEP.md`](README_STEP_BY_STEP.md) — walkthrough of the files, setup, features, and detailed test procedure.
- [`01_Test_Plan/`](01_Test_Plan/README.md) — requirements, scope, approach, environment, and exit criteria.
- [`02_Test_Case_Design/`](02_Test_Case_Design/README.md) — test cases using the required design techniques.
- [`03_Test_Execution/`](03_Test_Execution/README.md) — execution record and actual results.
- [`04_Defect_Reports/`](04_Defect_Reports/README.md) — defect log and report template.
- [`05_Test_Automation/`](05_Test_Automation/README.md) — Selenium smoke test and run instructions.
- [`06_Test_Reports/`](06_Test_Reports/README.md) — test execution summary.
- [`07_Screenshots/`](07_Screenshots/README.md) — captured desktop, tablet, mobile, validation, result, and automation evidence.
- [`Conclusion.md`](Conclusion.md) — conclusion and known limitations.

## Run the demo

Open `index.html` in a modern browser. If your browser restricts local storage on file URLs, serve the folder locally, for example:

```powershell
python -m http.server 8000
```

Then visit `http://localhost:8000`. See [`README_STEP_BY_STEP.md`](README_STEP_BY_STEP.md) for a complete walkthrough and test procedure.

## Demonstration checklist

1. Explain the modules and requirements.
2. Show the ballot, submit a valid demo vote, and show confirmation.
3. Try an invalid ID and a repeat vote.
4. Show the tally, close the election, and verify that voting is blocked.
5. Run the Selenium smoke test and present the execution summary and defect log.
6. Explain the local-only demo limitations.

## Repository maintenance

Use descriptive commits as the portfolio develops, for example `docs: add test plan`, `test: document ballot boundary cases`, and `feat: add election demo`. Before submission, replace student placeholders, add your own dated screenshots, and confirm the test execution record matches your run.
