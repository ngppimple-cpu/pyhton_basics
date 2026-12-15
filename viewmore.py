from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://www.tranktechnologies.com/")
    page.locator('//a[@href="https://www.icshomework.in/"]').click()
    page.wait_for_timeout(5000)
    