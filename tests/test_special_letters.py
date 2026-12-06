"""
    Tests special and letters on date boxes
"""

import pytest
from playwright.sync_api import expect

@pytest.mark.parametrize("day, month, year", [
    ("asd", "asd", "asd"),
    ("ghj", "ghj", "ghj"),
    ("!", "!!!", "!!!"),
    ("***", "^^^", "()()")
])


@pytest.mark.negative_path
def test_compressed_hours_letters_special(page, day, month, year):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.get_by_role("button", name="Start now").click()
    page.get_by_role("radio", name="Yes").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Day").fill(day)
    page.get_by_role("textbox", name="Month").fill(month)
    page.get_by_role("textbox", name="Year").fill(year)
    page.get_by_role("button", name="Continue").click()
    page.screenshot(path="artefacts/" + day + ".png", full_page=True)
    expect(page.get_by_text("There is a problem")).to_be_visible()

