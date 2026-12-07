"""
    A test to go forwards/backwards/forwards again in case of mistake is somewhere.
"""

from playwright.sync_api import expect

def test_page_opens(page):    
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.get_by_role("button", name="Start now").click()
    page.get_by_role("radio", name="Yes").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("link", name="Change   Does the employee").click() #vscode detected a unicode character here. disabled it. not sure what pycharm says.
    page.get_by_role("radio", name="No").check()
    page.get_by_role("button", name="Continue").click()
    page.get_by_role("radio", name="shifts").check()
    page.get_by_role("button", name="Continue").click()
    page.screenshot(path="artefacts/forwards_backwards.png", full_page=True)
    expect(page.get_by_role("group")).to_contain_text("for someone starting and leaving part way through a leave year")

