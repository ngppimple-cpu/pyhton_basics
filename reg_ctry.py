from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    page.locator('//input[@placeholder="First Name"]').fill("Nilesh")
    page.locator('//input[@placeholder="Last Name"]').fill("Pimple")
    page.locator('//textarea[@ng-model="Adress"]').fill("Pune Maharashtra")
    page.locator('//input[@ng-model="EmailAdress"]').type("nilesh@gmail.com")
    page.locator('//input[@ng-model="Phone"]').type("9021334444")
    page.locator('//input[@value="Male"]').click()
    page.locator('//input[@id="checkbox1"]').click()
    page.locator('//input[@id="checkbox2"]').click()
    page.locator('//select[@id="Skills"]').select_option("CSS")
    page.locator('//span[@role="presentation"]').click()
    page.locator('//input[@role="textbox"]').type("India")
    page.locator('//input[@role="textbox"]').press("Enter")
    page.locator('//select[@ng-model="yearbox"]').select_option("1991")
    page.locator('//select[@ng-model="monthbox"]').select_option("March")
    page.locator('//select[@ng-model="daybox"]').select_option("11")
    

    
    page.wait_for_timeout(5000)