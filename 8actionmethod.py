from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    page.goto('http://demo.automationtesting.in/Selectable.html')
    
    
    # Mouse Action
    # hover the dropdown
    page.wait_for_selector('//a[text()="SwitchTo"]').hover()
    
    # click on element
    page.wait_for_selector('//a[text()="SwitchTo"]').click()
    
    # Double Click
    page.wait_for_selector('//a[text()="SwitchTo"]').dblclick()
    
    # Right Click on Element
    page.wait_for_selector('//a[text()="SwitchTo"]').click(button="right")
    
    # Shift Click
    page.wait_for_selector('//a[text()="SwitchTo"]').click(modifiers=["Shift"])
    
    
    # keyboard
    page.wait_for_selector('//a[text()="SwitchTo"]').press("A")
    # A-Z , 0-9, F1-F12, All special character
    page.wait_for_selector('//a[text()="SwitchTo"]').press("$")
    
    # wait for 2 seconds
    page.wait_for_timeout(2000)
