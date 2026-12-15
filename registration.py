from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://demo.automationtesting.in/Register.html")

    # Enter First Name
    page.get_by_placeholder("First Name").fill("Nilesh")

    # Enter Last Name
    page.get_by_placeholder("Last Name").fill("Pimple")
    
    page.locator('//textarea[@ng-model="Adress"]').fill("Mumbai, Maharashtra, India")
    
    page.locator('//input[@ng-model="EmailAdress"]').fill("nilesh@gmail.com")
    
    page.locator('//input[@ng-model="Phone"]').fill("93384884848")
    
    page.locator('//input[@name="radiooptions" and @value="Male"]').check()
       
    page.locator('#checkbox1').check()  # Cricket
    page.locator('#checkbox2').check()  # Movies

    # Submit form
    page.locator("//button[@type='submit']").click()
    page.wait_for_timeout(5000)
    page.set_input_files('//input[@id="imagesrc"]',"C://Users//Dell//Documents//photo//p1.png") ## upload functionality
    page.wait_for_timeout(5000)

    browser.close()