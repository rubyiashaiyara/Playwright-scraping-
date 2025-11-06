from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    page.goto('https://demo.automationtesting.in/FileUpload.html')
    
    # ✅ Make sure file exists
    file_upload = os.path.abspath("test.txt")  # gives full path to the file
    
    # ✅ Correct XPath
    upload_location = page.wait_for_selector('//input[@id="input-4"]')
    
    # ✅ Upload the file
    upload_location.set_input_files(file_upload)
    
    page.wait_for_timeout(30000)
