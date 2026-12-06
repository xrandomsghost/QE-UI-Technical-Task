"""
    A smoke test for Firefox
"""

from playwright.sync_api import Playwright
import pytest

@pytest.mark.smoke
def test_firefox_load(playwright: Playwright):
    firefox = playwright.firefox
    browser = firefox.launch(headless=False, slow_mo=1000)
    page = browser.new_page()
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    heading = page.get_by_role("heading", name="Calculate holiday entitlement")
    page.screenshot(path="artefacts/smoke_test_firefox.png", full_page=True)
    assert heading.is_visible()