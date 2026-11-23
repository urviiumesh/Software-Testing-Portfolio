# Step-by-step guide: what exists and how to test it

This guide explains the demo and portfolio contents in order. The app is a fictional campus election simulation with browser-local sample data. It is not a real voting service.

## 1. Files and folders

- `index.html` contains the demo interface and its browser-side behavior.
- `README.md` is the submission-facing portfolio introduction. Fill in the student and faculty details there.
- `01_Test_Plan/` contains the feature requirements, scope, test approach, and entry/exit criteria.
- `02_Test_Case_Design/` contains cases designed with equivalence partitions, boundary values, decision tables, and state transitions.
- `03_Test_Execution/` records case status, test data, and observed results.
- `04_Defect_Reports/` provides the issue log and a reproducible report template.
- `05_Test_Automation/` contains a Selenium browser smoke test for the main valid vote flow.
- `06_Test_Reports/` summarizes coverage, results, and remaining limits.
- `07_Screenshots/` contains the captured overview, validation, confirmation, result, closed-election, mobile, and Selenium evidence.
- `Conclusion.md` summarizes learning outcomes and limitations.

## 2. Start the demo

1. Open `index.html` in a current Chrome, Edge, Firefox, or other modern browser.
2. If browser storage does not persist on a `file://` address, open a terminal in the repository folder and run `python -m http.server 8000`.
3. Navigate to `http://localhost:8000`.
4. The first view should show the election overview and a visible demo-only notice. Use the navigation to visit the ballot and results.
5. The starter tally has two fictional votes (`DEMO-001` for Maya Chen and `DEMO-002` for Jordan Patel). Eligible IDs are `DEMO-003` through `DEMO-006`; `DEMO-007` is invalid. Use the demo controls to reset between independent scenarios. State is local to that browser profile.

## 3. Run a manual happy-path test

1. Reset the demo state so the two documented starter votes are restored and the election reopens.
2. Confirm the election is open.
3. Open the ballot and enter an unused eligible demo voter ID such as `DEMO-003`.
4. Select one candidate. Check that the selection is visibly indicated.
5. Submit and accept the confirmation step if shown.
6. Verify that a success/receipt state appears and the participation or tally count increments once.
7. Re-enter the same ID and try to vote again. The second attempt should be blocked.
8. Open results and check that the selected candidate’s count increased by one.
9. Refresh the page and confirm the submitted demo state persists.

See `02_Test_Case_Design/` for the full set of expected outcomes and `03_Test_Execution/` for observed results from the recorded run.

## 4. Run the negative and boundary checks

Execute the cases in `02_Test_Case_Design/README.md` and record the result in `03_Test_Execution/README.md`:

- Submit with an empty ID, whitespace ID, or unknown ID.
- Submit without selecting a candidate.
- Use a duplicate ID after a successful vote.
- Close the election and attempt a vote.
- Reopen the election and check that a valid unused ID can vote.
- Reset data and confirm the baseline ballot and results return.

For every case, compare the actual response to its expected result. If they differ, save a screenshot, add a defect report with exact steps, and update the summary. If the app’s behavior differs from this guide, treat the observed behavior as evidence; do not write a passing result without running the case.

## 5. Run the Selenium smoke test

The test lives in `05_Test_Automation/selenium_smoke_test.py`. It uses Selenium WebDriver and a local Chrome/Chromium browser.

1. Install Python 3 and Chrome/Chromium.
2. From the repository root, install the dependency: `python -m pip install -r 05_Test_Automation/requirements.txt`.
3. Start a local server with `python -m http.server 8000`.
4. In a second terminal, run `python 05_Test_Automation/selenium_smoke_test.py`.
5. The script opens the app, resets test state, casts one sample ballot, checks for a confirmation, tally update, and duplicate-vote rejection, and prints pass/fail output. It saves a results screenshot and uses demo data only.

If your browser/driver setup differs, check the Selenium documentation and make sure the local server is still running. Do not use real voter information.

## 6. Capture evidence

Use `07_Screenshots/README.md` as a checklist. The folder contains the overview, ballot validation, confirmation, results, election-closed state, tablet and phone layouts, and Selenium result. Use synthetic IDs only.

## 7. Finish the faculty demonstration

1. Introduce the selected application and explain its fictional demo scope.
2. Identify the modules and map them to the requirements.
3. Explain which cases use each test design technique.
4. Run the happy path and at least one negative case live.
5. Show the execution record, any defects, automation output, and summary.
6. State that local browser storage and client-side controls are for demonstration only and are not secure election infrastructure.

Before submitting, complete the student details in `README.md`, replace or supplement sample evidence with your own execution, and include meaningful commits throughout your work.
