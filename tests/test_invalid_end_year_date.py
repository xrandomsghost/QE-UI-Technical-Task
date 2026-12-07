"""
    Tests for an end of year date 2002 and 2001
"""

import pytest
from playwright.sync_api import expect

@pytest.mark.parametrize("day, month, year", [
    ("02", "02", "2002"),
    ("01", "01", "2001"),
])

@pytest.mark.negative_path
def test_invalid_end_year(page, day, month, year):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.get_by_role("button", name="Start now").click()
    page.get_by_role("radio", name="No").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="shifts").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="for someone starting and").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Day").fill("06")
    page.get_by_role("textbox", name="Month").fill("12")
    page.get_by_role("textbox", name="Year").fill("2026")
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Day").fill(day)
    page.get_by_role("textbox", name="Month").fill(month)
    page.get_by_role("textbox", name="Year").fill(year)
    page.get_by_role("button", name="Continue").click()
    page.screenshot(path="artefacts/" + day + month + year +".png", full_page=True)
    expect(page.get_by_text("There is a problem")).to_be_visible()