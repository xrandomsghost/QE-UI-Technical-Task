"""
    A smoke test for desktop chrome loading
"""

import pytest

@pytest.mark.smoke
def test_page_opens(page):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    heading = page.get_by_role("heading", name="Calculate holiday entitlement")
    page.screenshot(path="artefacts/smoke_test.png", full_page=True)
    assert heading.is_visible()