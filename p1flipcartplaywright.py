
## এই কোডটি একসাথে ৩টি প্রডাক্ট ক্যাটাগরি আলাদা ট্যাবে খুলে প্রতিটির একাধিক পেজ স্ক্রল করে একসাথে লোড করে।
import asyncio
from playwright.async_api import async_playwright

async def open_product_pages(context, base_url, product_name):
    page = await context.new_page()
    for i in range(1, 4):
        url = base_url.format(i)
        await page.goto(url)
        await page.wait_for_timeout(2000)
    await page.wait_for_timeout(1000)
    return page

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        home = await context.new_page()
        await home.goto("https://www.flipkart.com/")
        await home.wait_for_timeout(2000)
        base_urls = {
            "Kajal": "https://www.flipkart.com/search?q=kajol&page={}",
            "Lipstick": "https://www.flipkart.com/search?q=lipstick&page={}",
            "Foundation": "https://www.flipkart.com/search?q=foundation&page={}"
        }
        
        await asyncio.gather(*[
            open_product_pages(context, url, name)
            for name, url in base_urls.items()
        ])
        await home.wait_for_timeout(5000)
        await browser.close()

asyncio.run(main())
