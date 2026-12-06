"""
    A happy path test for returning expected annual leave
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.parametrize("weekly_hours, days_per_week, expected_annual", [
    (25, 4.5, 140),
    (37.5, 5, 210),
])

@pytest.mark.happy_path
def test_compressed_hours(page, weekly_hours, days_per_week, expected_annual):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.get_by_role("button", name="Start now").click()
    page.get_by_role("radio", name="No").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="compressed hours").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="for a full leave year").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Number of hours worked per").fill(str(weekly_hours))
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Number of days worked per").fill(str(days_per_week))
    page.get_by_role("button", name="Continue").click()
    page.screenshot(path="artefacts/" + str(weekly_hours) + ".png", full_page=True)
    expect(page.get_by_text(f"{expected_annual:.0f} hours and 0 minutes holiday for the year"))