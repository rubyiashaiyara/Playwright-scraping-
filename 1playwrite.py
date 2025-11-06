#just open a window of google

from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page()
    page.goto("http://google.com")
    print('chrome successfully Opened')
    print(page.title())
    page.wait_for_timeout(3000)
    browser.close()
    
    #page.screenshot(path="example.png")
   