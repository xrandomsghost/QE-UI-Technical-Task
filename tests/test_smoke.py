def test_page_opens(page):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    heading = page.get_by_role("heading", name="Calculate holiday entitlement")
    assert heading.is_visible()