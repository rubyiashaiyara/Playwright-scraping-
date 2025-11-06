from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    # Go to website
    page.goto('https://www.redbus.in/')
    
    # Get all cookies
    my_cookies = context.cookies()
    print("Current cookies:", my_cookies)
    
    # Clear all cookies
    context.clear_cookies()
    print("Cookies cleared.")
    
    # Add new cookies
    new_cookies = [{
        'name': 'rabon',
        'value': 'fm5258',        
        'domain': '.redbus.in',   
        'path': '/'               
    }]
    
    #ontext.add_cookies(new_cookies)
    #print("New cookies added.")
    
    # Take full-page screenshot
    page.screenshot(path='test.png', full_page=True)
    print("Screenshot saved as test.png")

    browser.close()
