"""
    A smoke test for iPhone 17
"""

from playwright.sync_api import Playwright
import pytest

@pytest.mark.smoke
def test_mobile_load(playwright: Playwright):
    iphone_17_pro = playwright.devices['iPhone 17 Pro']
    browser = playwright.webkit.launch(headless=False, slow_mo=1000)
    context = browser.new_context(**iphone_17_pro)
    page = context.new_page()
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    heading = page.get_by_role("heading", name="Calculate holiday entitlement")
    page.screenshot(path="artefacts/smoke_test_phone.png", full_page=True)
    assert heading.is_visible()