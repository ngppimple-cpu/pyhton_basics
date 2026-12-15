from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False) 
    page=browser.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator('//input[@name="username"]').fill("Admin")
    page.locator('//input[@name="password"]').type("admin123")
    page.locator('//button[@type="submit"]').click()
    page.locator('//a[@href="/web/index.php/buzz/viewBuzz"]').click()
    page.locator('//textarea[@class="oxd-buzz-post-input"]').fill('Nilesh')
    page.wait_for_timeout(3000)
    page.locator('//button[@class="oxd-button oxd-button--medium oxd-button--main"]').click()
    
    page.wait_for_timeout(50000)
    
    
    
# username: //input[@name="username"]
# password: //input[@name="password"]
# login: //button[@type="submit"]