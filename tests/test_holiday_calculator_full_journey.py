from playwright.sync_api import expect

def test_page_opens(page):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.get_by_role("button", name="Start now").click()
    page.get_by_role("radio", name="No").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="days worked per week").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="for a full leave year").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("textbox", name="Number of days worked per").click()
    page.get_by_role("textbox", name="Number of days worked per").fill("3.5")
    page.get_by_role("button", name="Continue").click()
    expect(page.get_by_text("The statutory holiday entitlement is 19.6 days holiday")).to_be_visible()