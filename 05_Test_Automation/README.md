# Selenium automation activity

This folder contains a browser automation smoke test for the successful demo voting flow. It is the portfolio's additional testing activity. The Selenium test supplements manual technique-based cases; it does not replace them.

## Prerequisites

- Python 3.9 or newer
- Chrome or Chromium installed
- Internet access for first-time installation of Selenium, unless it is already installed
- The app served locally at `http://localhost:8000`

## Run

From the repository root, install dependencies, start the local server in one terminal, and run the test in a second terminal:

```powershell
python -m pip install -r 05_Test_Automation/requirements.txt
python -m http.server 8000
```

```powershell
python 05_Test_Automation/selenium_smoke_test.py
```

The script resets the demo fixture, submits one candidate choice using `DEMO-003`, asserts the confirmation and updated result, then verifies that a repeat attempt is rejected. It prints the outcome, saves `07_Screenshots/06-selenium-results.png`, and exits with a nonzero code on failure. It must not use real election or personal data.

## Limitations

This is a small deterministic smoke test. It does not verify security, privacy, accessibility comprehensively, concurrency, or server behavior. Browser driver provisioning may require a compatible Chrome/Chromium driver or a Selenium version that supports automatic driver management. Record browser/version and output in `03_Test_Execution/README.md`.
