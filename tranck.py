from playwright.sync_api import sync_playwright
with sync_playwright() as p:
        browser=p.chromium.launch(headless=False)
        page=browser.new_page()
        page.goto("https://www.tranktechnologies.com/")
        
        #vertical drop down
        #Trading
        var=page.locator('(//a[@href="#"])[2]')
        trd=page.locator('(//a[@href="https://www.tranktechnologies.com/stock-trading-mobile-app-development-company"])[1]')
        pta=page.locator('(//a[@href="https://www.tranktechnologies.com/paper-trading-app-development-company"])[1]')
        cfd=page.locator('(//a[@href="https://www.tranktechnologies.com/cfd-trading-app-development-company"])[1]')
        alg=page.locator('(//a[@href="https://www.tranktechnologies.com/algo-trading-app-development-company"])[1]')
        cus=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-trading-software-development-company"])[1]')
        web=page.locator('(//a[@href="https://www.tranktechnologies.com/webportal-trading-development"])[1]')
        
        list=[trd,pta,cfd,alg,cus,web]
        for i in list:
                var.hover()
                trd.hover()
                i.click()
                page.wait_for_load_state('load')
                page.go_back()         
                page.wait_for_timeout(1000)
        
        #Retail and Ecommerce
        ret_com=page.locator('//strong[text()="Retail and Ecommerce"]')
        ret1=page.locator('(//a [@href="https://www.tranktechnologies.com/ecommerce-web-development-company"])[1]')
        ret2=page.locator('(//a[@href="https://www.tranktechnologies.com/ecommerce-app-development"])[1]')
        
        list_re=[ret1,ret2]
        for i in list_re:
                var.hover()
                ret_com.hover()
                i.click()
                page.wait_for_load_state('load')
                page.go_back()         
                page.wait_for_timeout(1000)
        
        #Healthcare
        health=page.locator('//strong[text()="Healthcare"]')
        dt=page.locator('(//a[@href="https://www.tranktechnologies.com/diet-and-nutrition-app-developement"])[1]')
        hl=page.locator('(//a [@href="https://www.tranktechnologies.com/health-tracking-app"])[1]')
        
        list_hl=[dt,hl]
        for i in list_hl:
                var.hover()
                health.hover()
                i.click()
                page.wait_for_load_state('load')
                page.go_back()         
                page.wait_for_timeout(3000)
                
        #Fintech
        mb=page.locator('(//a[@href="https://www.tranktechnologies.com/fintech-mobile-app-development-company"])[1]')
        pos=page.locator('(//a[@href="https://www.tranktechnologies.com/pos-software-development-company"])[1]')
        page.wait_for_timeout(1000)
        cry=page.locator('(//a[@href="https://www.tranktechnologies.com/cryptocurrency-mobile-app-development-company"])[1]')
        
        list_F=[mb,pos,cry]
        for i in list_F:
                var.hover()
                mb.hover()
                i.click()
                page.wait_for_load_state('load')
                page.go_back()
                page.wait_for_timeout(3000)
                
        #custom app
        cust=page.locator('//strong[text()="Custom App"]')
        de=page.locator('(//a[@href="https://www.tranktechnologies.com/desktop-application-development-company"])[1]')
        hr=page.locator('(//a[@href="https://www.tranktechnologies.com/hrm-application-development-company"])[1]')
        tr=page.locator('(//a[@href="https://www.tranktechnologies.com/travel-mobile-app-development-company"])[1]')
        dt=page.locator('(//a[@href="https://www.tranktechnologies.com/dating-app-development-company"])[1]')
        cu=page.locator('(//a[@href="https://www.tranktechnologies.com/usa/custom-crm-development-company-usa"])[1]')
        cus=page.locator('(//a[@href="https://www.tranktechnologies.com/custom-crm-development-company"])[1]')
        er=page.locator('(//a[@href="https://www.tranktechnologies.com/erp-app-development-company"])[1]')
        el=page.locator('(//a[@href="https://www.tranktechnologies.com/e-learning-mobile-app-development-company"])[1]')
        re=page.locator('(//a[@href="https://www.tranktechnologies.com/real-estate-mobile-app-development-company"])[1]')
        
        list_cust=[de,hr,tr,dt,cu,cus,er,el,re]
        for i in list_cust:
                var.hover()
                cust.hover()
                i.click()
                page.wait_for_load_state('load')
                page.go_back()
                page.wait_for_timeout(3000)
                
        #Technology drop down
        #eCommerce Development
        tech=page.locator('(//a[@href="#"])[5]')
        ecm=page.locator('//strong[text()="eCommerce Development"]')
        mag=page.locator('(//a[@href="https://www.tranktechnologies.com/magento-development"])[1]')
        code = page.locator('(//a[@href="https://www.tranktechnologies.com/codeigniter-development"])[1]')
        big = page.locator('(//a[@href="https://www.tranktechnologies.com/big-commerce"])[1]')
        cs = page.locator('(//a[@href="https://www.tranktechnologies.com/cs-cart-development"])[1]')
        nop = page.locator('(//a[@href="https://www.tranktechnologies.com/nopcommerce-design-and-development-company"])[1]')
        lar = page.locator('(//a[@href="https://www.tranktechnologies.com/laravel-development"])[1]')
        dr = page.locator('(//a[@href="https://www.tranktechnologies.com/drupal-development"])[1]')
        jo = page.locator('(//a[@href="https://www.tranktechnologies.com/joomla-development"])[1]')
        ex = page.locator('(//a[@href="https://www.tranktechnologies.com/express-js-development"])[1]')
        op = page.locator('(//a[@href="https://www.tranktechnologies.com/opencart-development"])[1]')
        wp = page.locator('(//a[@href="https://www.tranktechnologies.com/wordpress-development"])[1]')
        sh = page.locator('(//a[@href="https://www.tranktechnologies.com/shopify-development"])[1]')
        nd = page.locator('(//a[@href="https://www.tranktechnologies.com/node-js-development"])[1]')
        woo = page.locator('(//a[@href="https://www.tranktechnologies.com/woocommerce-development"])[1]')
        pre = page.locator('(//a[@href="https://www.tranktechnologies.com/prestashop-development"])[1]')
        wi = page.locator('(//a[@href="https://www.tranktechnologies.com/wix-development"])[1]')
        re = page.locator('(//a[@href="https://www.tranktechnologies.com/react-js-development"])[1]')
                
        list_tech = [mag,code, big, cs, nop, lar, dr, jo, ex, op, wp, sh, nd, woo, pre, wi, re]
        for i in list_tech:        
                tech.hover()
                ecm.hover()
                i.click()
                page.wait_for_load_state('load')
                page.go_back()
                page.wait_for_timeout(1000) 
                
        #Mobile App Development
        mad=page.locator('//strong[text()="Mobile App Development"]')
        app=page.locator('(//a [@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        react = page.locator('(//a [@href="https://www.tranktechnologies.com/react-native-mobile-app-development"])[1]')
        flutter = page.locator('(//a [@href="https://www.tranktechnologies.com/flutter-mobile-app-development"])[1]')
        swift = page.locator('(//a [@href="https://www.tranktechnologies.com/swift-mobile-app-development"])[1]')
        enterprise = page.locator('(//a [@href="https://www.tranktechnologies.com/enterprise-mobile-app-development"])[1]')
        kotlin = page.locator('(//a [@href="https://www.tranktechnologies.com/kotlin-mobile-app-development"])[1]')
        ionic = page.locator('(//a [@href="https://www.tranktechnologies.com/ionic-mobile-app-development"])[1]')
        appointment = page.locator('(//a [@href="https://www.tranktechnologies.com/appointment-booking-development"])[1]')
        
        list_app = [app,react, flutter, swift, enterprise, kotlin, ionic, appointment]
        for i in list_app:
                tech.hover()
                mad.hover()
                i.click()
                page.wait_for_load_state('load')
                page.go_back()
                page.wait_for_timeout(1000)
        ##About us
        abt=page.locator('(//a[@href="https://www.tranktechnologies.com/about"])[1]').click()
        
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(3000)
        footer=page.get_by_text("Follow Us", exact=True).last
        footer.scroll_into_view_if_needed()
        page.wait_for_timeout(2000)
        fb=page.locator('//img[@src="https://www.tranktechnologies.com/assets/new-assets/facebook.png"]')
        page.wait_for_timeout(1000)
        lnk=page.locator('//img[@src="https://www.tranktechnologies.com/assets/new-assets/linkedin.png"]')
        page.wait_for_timeout(1000)
        inst=page.locator('//img[@src="https://www.tranktechnologies.com/assets/new-assets/Insta.png"]')
        page.wait_for_timeout(1000)
        pint=page.locator('//img[@src="https://www.tranktechnologies.com/assets/new-assets/pinterest.png"]')
        page.wait_for_timeout(1000)
        twit=page.locator('//img[@src="https://www.tranktechnologies.com/assets/new-assets/twitter.png"]')
        page.wait_for_timeout(1000)
        you=page.locator('//img[@src="https://www.tranktechnologies.com/assets/new-assets/youtube.png"]')
        page.wait_for_timeout(1000)
        #qua=page.locator('//img[@src="https://www.tranktechnologies.com/assets/new-assets/quora.png"]')
        page.wait_for_timeout(1000)
        list_social=[fb,lnk,inst,pint,twit,you]
        for i in list_social:
                with page.expect_popup() as p:
                        i.click()
                        page.wait_for_timeout(5000)
                new_tab=p.value
                new_tab.close()          
                
        #Blog    
        page.locator('(//a[@href="https://www.tranktechnologies.com/blog/"])[1]').click()
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(3000)
        footer=page.get_by_text("Categories", exact=True).last
        footer.scroll_into_view_if_needed() 
        app=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/app-development/"])[1]')
        # footer=page.get_by_text("Categories", exact=True).last
        # footer.scroll_into_view_if_needed() 
        crm=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/crm-development/"])[1]')
        page.wait_for_timeout(1000)
        mail=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/email-marketing/"])[1]')
        page.wait_for_timeout(1000)
        sft=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-development/"])[1]')
        page.wait_for_timeout(1000)
        art=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/artificial-intelligence/"])[1]')
        page.wait_for_timeout(1000)
        dgl=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/digital-marketing/"])[1]')
        page.wait_for_timeout(1000)
        grp=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/graphic-design/"])[1]')
        page.wait_for_timeout(1000)
        ui=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ui-ux-design/"])[1]')
        page.wait_for_timeout(1000)
        ct=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/content-marketing/"])[1]')
        page.wait_for_timeout(1000)
        ec=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/ecommerce-development/"])[1]')
        page.wait_for_timeout(1000)
        it=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/software-it-company/"])[1]')
        page.wait_for_timeout(1000)
        wb=page.locator('(//a[@href="https://www.tranktechnologies.com/blog/category/web-development/"])[1]')
        page.wait_for_timeout(1000)
        list_cat=[app,crm,mail,sft,art,dgl,grp,ui,ct,ec,it,wb]
        for i in list_cat:
                i.click()       
                page.wait_for_load_state("domcontentloaded")
                page.wait_for_timeout(1000)
                page.go_back()
                page.wait_for_load_state("domcontentloaded")
                page.wait_for_timeout(1000)
                
        #Contact us
        page.locator('(//a[@href="https://www.tranktechnologies.com/contact-us"])[1]').click()
        page.wait_for_timeout(3000)
        
        #portfolio
        page.locator('//a[@href="https://www.tranktechnologies.com/portfolio"]').click()
        #page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(1000)
        footer=page.get_by_text("Our Projects", exact=True).last
        footer.scroll_into_view_if_needed() 
        page.wait_for_timeout(5000)
        ics=page.locator('(//a[@href="https://www.icshomework.in/"])[1]')
        page.wait_for_timeout(5000)
        wng=page.locator('(//a[@href="https://www.wingspharma.com/"])[1]')
        page.wait_for_timeout(5000)
        page.wait_for_load_state("domcontentloaded")
        ar=page.locator('(//a[@href="https://arenasonipat.com/"])[1]')
        page.wait_for_timeout(5000)
        page.wait_for_load_state("domcontentloaded")
        hom=page.locator('(//a[@href="https://home360stores.com/"])[1]')
        page.wait_for_timeout(5000)
        page.wait_for_load_state("domcontentloaded")
        cor=page.locator('(//a[@href="https://cordscable.tranktechnologies.com/"])[1]')
        page.wait_for_timeout(5000)
        list_port=[ics,wng,ar,hom,cor]
        for i in list_port:
                i.click()
                page.wait_for_load_state('load')
                page.wait_for_timeout(5000)
