from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)
    page=browser.new_page()
    page.goto("https://demo.automationtesting.in/Register.html")
    page.locator('//input[@ng-model="FirstName"]').fill("Nilesh")
    page.locator('//input[@ng-model="LastName"]').fill("Pimple")
    page.locator('//textarea[@ng-model="Adress"]').fill("Pune Maharashtra")
    page.locator('//input[@ng-model="EmailAdress"]').fill("nilesh@gmail.com")
    page.locator('//input[@ng-model="Phone"]').fill("98388388338")
    page.locator('//input[@value="Male"]').check()
    page.locator('//input[@value="Cricket"]').check()
    page.locator('//input[@value="Movies"]').check()
    #page.locator('//select[@ng-model="Language"]').select_option("English")
    page.locator('//select[@ng-model="Skill"]').select_option("CSS")
    ##page.locator('//span[@role="combobox"]').select_option("India")
    page.locator('//input[@ng-model="Password"]').type("Amit")   
    page.locator('//input[@ng-model="CPassword"]').type("Amit")   
    
    page.wait_for_timeout(50000)
    browser.close()
        

    
    
    