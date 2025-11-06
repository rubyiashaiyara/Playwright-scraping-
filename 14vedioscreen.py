from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    
    #Vedio Directory
    context = browser.new_context(record_video_dir='./vedios')
    page = context.new_page()
    
    
    page.goto('https://iubat.online/Student/login')
    StudentId = page.locator('input[name="txtstudent_userid"]')
    StudentId.type('22103043')
    
    password = page.locator('input[name="txtstdpassword"]')
    password.type('rabonti@2')
    
    page.screenshot(path='./screenshots/loginpage.png')
    page.wait_for_selector('//button[@type="submit"]').click()
    page.wait_for_timeout(3)
    page.screenshot(path='./screenshorts/homepage.png')
    page.wait_for_timeout(3)
    context.close()
    