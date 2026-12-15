from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    page.locator('//input[@ng-model="FirstName"]').fill("Nilesh")
    page.locator('//input[@ng-model="LastName"]').fill("Pimple")
    page.locator('//textarea[@ng-model="Adress"]').fill("Pune Maharashtra")
    page.locator('//input[@ng-model="EmailAdress"]').fill("nilesh@gmail.com")
    page.locator('//input[@ng-model="Phone"]').fill("999339999933")
    page.locator('//input[@value="Male"]').click()
    page.locator('//input[@id="checkbox1"]').check()
    page.locator('//input[@id="checkbox2"]').check()
    page.locator('//select[@ng-model="Skill"]').select_option('CSS')
    page.locator('//select[@ng-model="yearbox"]').select_option('2015')
    page.locator('//select[@ng-model="monthbox"]').select_option('March')
    page.locator('//select[@ng-model="daybox"]').select_option('19')
    
    page.wait_for_timeout(50000)
    browser.close()
    
    

    