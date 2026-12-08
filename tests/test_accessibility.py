"""
    A quick accessibility check. This test can be considered flakey due the fact that at the moment it has known failures but if they are updated then the report isnt needed.
"""

import pytest
from axe_playwright_python.sync_playwright import Axe

AXE = Axe()

#used AI to get this working as the instructions weren't 100% clear to me.
@pytest.mark.accessibility_check
def test_page_accessibility(page):
    page.goto("https://www.gov.uk/calculate-your-holiday-entitlement")
    page.wait_for_load_state("networkidle") # was recommended as was told by the AI that this is very heavy on Javascript so recommended to make sure everything has loaded correctly.
    results = Axe().run(page)
    report = results.generate_report()
    with open('artefacts/output_failures.txt', 'w') as file:
            file.write(report)
    assert results.violations_count == 0
    
    