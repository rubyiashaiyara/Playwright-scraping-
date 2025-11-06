from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://iubat.online/Student/login')
    
    # # Username
    # # username_element = page.wait_for_selector('//input[@name="txtstudent_userid"]') 
    # # username_element.type('22103043')
    
    # xpath - Relative xpath
    #Using attribute - //tagname[@attributename ="value"
    
    # Password
    # # password_element = page.wait_for_selector('//input[@placeholder="Password"]') 
    # # password_element.type('rabonti@2')
    
    #text - //tagname[text()="text"]
    page.wait_for_selector('//p[text()="forgot"]').click()
    page.wait_for_timeout(5)
    
    
    
    #contains
    # attribute - //tagname[contains(@attribute,"value")]
    # //label[conains(text(), "Username")]
    # //input[contains(@placeholder,"User")]
    
    #starts-with
    #ends-with
    