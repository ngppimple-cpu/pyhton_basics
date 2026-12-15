from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False) 
    page=browser.new_page()
    page.goto("https://demoblaze.com/index.html")
    page.locator('//a[@id="login2"]').click()
    #page.locator("#login2").click()
    #page.locator('//button[@id="login2"]').click()
    page.locator('//input[@id="loginusername"]').fill("ngppp")
    page.locator('//input[@id="loginpassword"]').type("Nilesh@123")
    page.locator('//button[@onclick="logIn()"]').click()
    page.wait_for_timeout(5000)
    page.locator('(//a[@class="list-group-item"])[3]').click()
    page.wait_for_timeout(5000)
    page.locator('(//a[@class="hrefch"])[1]').click()
    page.wait_for_timeout(3000)
    page.once("dialog",lambda dialog: dialog.accept())
    page.locator('//a[@class="btn btn-success btn-lg"]').click()   #add to cart
    page.wait_for_timeout(5000)
    page.locator('//a[@id="cartur"]').click()
    page.locator('//button[@class="btn btn-success"]').click()
    page.wait_for_timeout(3000)
    
    
    