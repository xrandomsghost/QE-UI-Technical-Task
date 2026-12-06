"""
    A happy path test for how much annual leave for days peer week
"""

import pytest
from playwright.sync_api import expect

@pytest.mark.parametrize("days_per_week, expected_annual", [
    (3.5, 19.6),
    (2.5, 14),
])

@pytest.mark.happy_path
def test_page_opens(page, days_per_week, expected_annual):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.get_by_role("button", name="Start now").click()
    page.get_by_role("radio", name="No").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="days worked per week").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="for a full leave year").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Number of days worked per").fill(str(days_per_week))
    page.get_by_role("button", name="Continue").click()
    page.screenshot(path="artefacts/" + str(days_per_week) + ".png", full_page=True)
    expect(page.get_by_text(f"{expected_annual:.0f} hours and 0 minutes holiday for the year"))