from playwright.sync_api import sync_playwright  ##navigation comaand
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False) 
    page=browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator('//input[@name="username"]').fill("Admin")
    page.locator('//input[@name="password"]').type("admin123")
    page.screenshot(path="login.png")
    page.locator('//button[@type="submit"]').click()
    page.wait_for_timeout(2000)
    page.go_back()
    page.wait_for_timeout(2000)
    page.go_forward()
    page.wait_for_timeout(2000)
    page.reload()
    
    page.wait_for_timeout(5000)