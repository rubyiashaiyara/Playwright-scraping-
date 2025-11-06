from playwright.sync_api import sync_playwright
import os

def download_handle(download):
    os.makedirs('./files', exist_ok=True)
    location_file = './files/test.zip'
    download.save_as(location_file)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()
    
    page.goto('https://demo.imacros.net/Automate/Downloads')
    page.on('download', download_handle)
    
    page.wait_for_selector('//a[@href="/Content/Download.zip"]').click()
    page.wait_for_timeout(2000)
