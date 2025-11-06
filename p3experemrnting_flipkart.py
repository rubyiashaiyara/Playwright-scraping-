
## এই কোডটি Flipkart 1 প্রডাক্টের 3 পেজ স্ক্রল করে নাম, দাম, রেটিং, etc (40 product for each page) সংগ্রহ করে লিস্টে সংরক্ষণ করে।

from playwright.sync_api import sync_playwright
import time


def scrape_foundation_products():
    with sync_playwright() as p:
        # Launch Browser
        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()

        results = []

        # Loop through 3 pages
        for page_num in range(1, 4):
            print(f"\n{'='*70}")
            print(f"  Scraping Foundation Products | Page {page_num}")
            print(f"{'='*70}\n")

            # Go to Flipkart Search Page with page number
            search_url = f"https://www.flipkart.com/search?q=foundation&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page={page_num}"
            page.goto(search_url, wait_until="domcontentloaded")
            page.wait_for_timeout(3000)

            # Scroll down to load all products
            print("Scrolling to load products...")
            last_height = page.evaluate("document.body.scrollHeight")
            while True:
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                time.sleep(1)
                new_height = page.evaluate("document.body.scrollHeight")
                if new_height == last_height:
                    break
                last_height = new_height

            # Wait for product elements to load
            page.wait_for_selector("._75nlfW", timeout=10000)

            # Each ._75nlfW contains multiple product divs
            product_rows = page.locator("._75nlfW")
            row_count = product_rows.count()
            total_products = 0

            print(f"Found {row_count} product rows on page {page_num}. Extracting...\n")

            # Loop through each row and its direct product divs
            for row_index in range(row_count):
                row = product_rows.nth(row_index)
                product_divs = row.locator(":scope > div")
                product_count = product_divs.count()
                total_products += product_count

                for i in range(product_count):
                    try:
                        product = product_divs.nth(i)

                        # Extract product image and title
                        product_images = product.locator("img")
                        image_link = product_images.nth(0).get_attribute('src')
                        product_title = product_images.nth(0).get_attribute('alt')

                        # Extract product link
                        product_all_links = product.locator('a')
                        product_link = product_all_links.nth(0).get_attribute('href')

                        # Extract product price
                        product_all_prices = product.locator("div:has-text('₹')")
                        product_price = product_all_prices.nth(-1).inner_text()
                        product_price = product_price.strip() if product_price else "N/A"

                        # Extract rating (if available)
                        rating_element = product.locator(".XQDdHH")
                        rating = rating_element.inner_text() if rating_element.count() > 0 else "N/A"

                        if not product_title:
                            continue

                        # Store result
                        results.append({
                            "page": page_num,
                            "title": product_title,
                            "price": product_price,
                            "rating": rating,
                            "image_link": image_link,
                            "product_link": f"https://www.flipkart.com{product_link}" if product_link else "N/A"
                        })

                        # Print extracted info
                        print(f"[Page {page_num}] Product {len(results)}: {product_title}")
                        print(f"Price: {product_price}")
                        print(f"Rating: {rating}")
                        print("-" * 70)

                    except Exception as e:
                        print(f"Error extracting product {i+1} in row {row_index+1}: {e}")
                        continue

            print(f"≈ Found {total_products} product cards on page {page_num}.\n")

        browser.close()
        print(f"\n✅ Scraping completed! Total products collected: {len(results)}")
        return results


if __name__ == '__main__':
    products = scrape_foundation_products()
