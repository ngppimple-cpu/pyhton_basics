from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://demoqa.com/automation-practice-form")
 
    page.locator('//iframe[@id="goog_plcm_frame"]').select_option('NCR')
 
    page.wait_for_timeout(50000)
    browser.close()
    
    

    