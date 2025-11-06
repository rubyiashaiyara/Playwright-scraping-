from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    try:
        
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto('https://demo.automationtesting.in/Selectable.html')
        
        #store multiple elements using list
        
        #for testing wrong click if its comment then it will run 
        page.query_selector('d//[@sf==werf]').click()
        
        #for 'b' it fetches table tests 14 texts here 
        elements = page.query_selector_all('b')
        print(len(elements))
        
        for i in elements:
            print(i.text_content())
        page.wait_for_timeout(5)
        
        
        #for all link 
        # elements = page.query_selector_all('a')
        # print(len(elements))
        
        # for i in elements:
        #     print(i.get_attribute('href'))
        # page.wait_for_timeout(5)
        
    except Exception as e:
        print(str(e))
    finally:
        print('Execute')