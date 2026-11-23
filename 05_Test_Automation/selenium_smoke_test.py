"""Selenium smoke test for the local, fictional election demo."""
from __future__ import annotations

import os
from pathlib import Path
import sys

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.environ.get("ELECTION_DEMO_URL", "http://127.0.0.1:8000")
ROOT = Path(__file__).resolve().parents[1]
SCREENSHOT_DIR = ROOT / "07_Screenshots"
WAIT_SECONDS = 8


def test_smoke() -> None:
    options = Options()
    if os.environ.get("SELENIUM_HEADED") != "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, WAIT_SECONDS)

    def click(selector: str) -> None:
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector))).click()

    def value(selector: str) -> str:
        return driver.execute_script("return document.querySelector(arguments[0]).textContent.trim()", selector)

    try:
        driver.get(BASE_URL)
        wait.until(EC.visibility_of_element_located((By.ID, "overview-heading")))

        click('[data-testid="reset-demo"]')
        click("#reset-confirm")
        wait.until(lambda browser: browser.execute_script("return document.querySelector('#result-total').textContent.trim()") == "2")
        assert value("#overview-status") == "Voting open", "reset should restore an open election"

        click('[data-testid="nav-ballot"]')
        voter = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '[data-testid="voter-id"]')))
        voter.clear()
        voter.send_keys("DEMO-003")
        click('[data-testid="candidate-jordan"]')
        click('[data-testid="vote-submit"]')
        wait.until(lambda browser: browser.find_element(By.ID, "vote-dialog").get_attribute("open") is not None)
        assert value("#review-choice") == "Jordan Patel", "confirmation should match the selected candidate"
        click('[data-testid="vote-confirm"]')
        wait.until(lambda browser: browser.execute_script("return document.querySelector('#result-total').textContent.trim()") == "3")
        assert value("#jordan-votes") == "2", "selected candidate tally should increment once"
        assert driver.find_element(By.ID, "receipt").is_displayed(), "successful vote should show a demo receipt"
        print("PASS: valid demo ballot was confirmed and counted once")

        voter = driver.find_element(By.CSS_SELECTOR, '[data-testid="voter-id"]')
        voter.clear()
        voter.send_keys("DEMO-003")
        click('[data-testid="candidate-maya"]')
        click('[data-testid="vote-submit"]')
        assert "already has a recorded ballot" in value("#ballot-error"), "repeat vote should be rejected"
        assert value("#result-total") == "3", "repeat attempt must not change the tally"
        print("PASS: duplicate demo voter ID was blocked without changing the tally")

        click('[data-testid="nav-results"]')
        wait.until(lambda browser: browser.execute_script("return document.querySelector('#result-total').textContent.trim()") == "3")
        wait.until(lambda browser: browser.execute_script("return getComputedStyle(document.querySelector('.page.active')).opacity") == "1")
        driver.execute_script("document.querySelector('#toast').classList.remove('show')")
        wait.until(lambda browser: browser.execute_script("return getComputedStyle(document.querySelector('#toast')).opacity") == "0")
        SCREENSHOT_DIR.mkdir(exist_ok=True)
        screenshot = SCREENSHOT_DIR / "06-selenium-results.png"
        driver.save_screenshot(str(screenshot))
        print(f"PASS: results show three demo ballots; screenshot saved to {screenshot}")
        print(f"Browser: {driver.capabilities.get('browserName')} {driver.capabilities.get('browserVersion')}")
    finally:
        try:
            click('[data-testid="nav-overview"]')
            click('[data-testid="reset-demo"]')
            click("#reset-confirm")
        except Exception:
            pass
        driver.quit()


if __name__ == "__main__":
    try:
        test_smoke()
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        raise
