#log in 

from playwright.sync_api import sync_playwright
import asyncio
import time

with sync_playwright() as play:
    browser = play.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto('https://iubat.online/Student/login')
    
    #cssSelector - id - #, class - ., attribute tagname[attribute = "value"]
    
    #for console-- ctrl+shift+i
    
    # id using 
    # emailtextbox = page.wait_for_selector('#email')
    # emailtextbox.type('test@gmail.com')
    
    
    #tagname[attribute = "value"]
    
    StudentId = page.locator('input[name="txtstudent_userid"]')
    StudentId.type('22103043')
    
    password = page.locator('input[name="txtstdpassword"]')
    password.type('rabonti@2')
    
    loginbutton = page.locator('button[type="submit"]')
    loginbutton.click()
    
    time.sleep(5)
    browser.close()
    
    
    #another way for log in 
    # page.wait_for_selector('input[name="txtstudent_userid"]')
    # StudentId = page.locator('input[name="txtstudent_userid"]')
    # StudentId.type('22103043')
    
    
    # page.wait_for_selector('input[name="txtstdpassword"]')
    # password = page.locator('input[name="txtstdpassword"]')
    # password.type('rabonti@2')
    
    # loginbutton = page.locator('button[type="submit"]')
    # loginbutton.click()
    
    # time.sleep(5)
    # browser.close()
    
    
    
     # # Username
    # username_element = page.wait_for_selector('//input[@name="txtstudent_userid"]')
    # username_element.type('22103043')

    # # Password
    # password_element = page.wait_for_selector('//input[@placeholder="Password"]')
    # password_element.type('rabonti@2')

    # # Login button
    # login_element = page.wait_for_selector('//button[@type="submit"]')
    # login_element.click()