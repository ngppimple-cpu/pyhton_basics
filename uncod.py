from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False) 
    page=browser.new_page()
    page.goto("https://uncodemy.com/")
    hct=page.locator('//button[@id="homeCategoriesBtn"]')
    
    ds=page.locator('//button[text()="Data Science"]')
    fsd=page.locator('//button[text()="Full Stack Development"]')
    st=page.locator('//button[text()="Software Testing"]')
    dm=page.locator('//button[text()="Digital Marketing"]')
    jt=page.locator('//button[text()="Java Technology"]')
    nt=page.locator('//button[text()="Network & Security"]')
    pl=page.locator('//button[text()="Programming Language"]')
    ct=page.locator('//button[text()="Cloud Tools"]')
    cd=page.locator('//button[text()="CAD Training"]')
    gd=page.locator('//button[text()="Graphic Designing"]')
    
    ##data sceince
    dsm=page.locator('//a[@href="/course/data-science-machine-learning-using-python-training-course-in-noida"]')
    dau=page.locator('//a[@href="/course/data-analytics-using-python-training-course-in-noida"]')
    mlu=page.locator('//a[@href="/course/machine-learning-using-python-training-course-in-noida"]')
    aiu=page.locator('//a[@href="/course/ai-using-python-training-course-in-noida"]')
    bau=page.locator('(//a[@href="/course/business-analyst-training-course-in-noida"])[1]')
    pyu=page.locator('(//a[@href="/course/python-training-course-in-noida"])[1]')
    
    ##ful stack development
    fsn=page.locator('//a[@href="/course/full-stack-with-nodejs-training-course-in-noida"]')
    pfs=page.locator('(//a[@href="/course/python-full-stack-training-course-in-noida"])[1]')
    jfs=page.locator('//a[@href="/course/java-full-stack-using-react-training-course-in-noida"]')
    wd=page.locator('(//a[@href="/course/web-designing-training-course-in-noida"])[1]')
    ang=page.locator('(//a[@href="/course/angular-training-course-in-noida"])[1]')
    rjs=page.locator('(//a[@href="/course/react-js-training-course-in-noida"])[1]')
    mean=page.locator('(//a[@href="/course/mean-stack-development-training-course-in-noida"])[1]')
    mern=page.locator('(//a[@href="/course/mern-stack-development-training-course-in-noida"])[1]')
    
    ds_list=[dsm,dau,mlu,aiu,bau,pyu]
    for i in ds_list:
        hct.hover()
        ds.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()
    
    fs_list=[fsn,pfs,jfs,wd,ang,rjs,mean,mern]
    for i in fs_list:
        hct.hover()
        fsd.hover()
        i.click()
        page.wait_for_load_state('load')
        page.go_back()
        
        
    page.wait_for_timeout(3000)
    