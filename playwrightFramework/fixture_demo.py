import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()
        
@pytest.fixture(scope="function")
def page(browser):
    page = browser.new_page()
    yield page
    page.close()
    
def test_goto_google(page):
    page.goto('https://www.google.com')
    assert 'Google' in page.title()


def test_login(browser):
    # Fixed typos and syntax
    page = browser.new_page()
    page.goto('https://practicetestautomation.com/practice-test-login/')
    page.fill('#username', 'student')
    page.fill('#password', 'Password123')
    page.click('#submit')

    assert 'Logged In Successfully' in page.title()
    page.close()
