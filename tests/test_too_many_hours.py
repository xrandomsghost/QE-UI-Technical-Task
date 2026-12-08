
"""
    Tests for an end of year date 2002 and 2001
"""

import pytest
from playwright.sync_api import expect

@pytest.mark.negative_path
def test_too_many_hours_week(page):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.get_by_role("button", name="Start now").click()
    page.get_by_role("radio", name="No").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="hours worked per week").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="for a full leave year").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Number of hours worked per").fill("200")
    page.get_by_role("button", name="Continue").click()
    page.screenshot(path="artefacts/too_many_hours_week.png", full_page=True)
    expect(page.get_by_text("You can enter a maximum of 168 hours per week"))