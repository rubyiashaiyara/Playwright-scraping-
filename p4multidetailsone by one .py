
##3 প্রোডাক্ট এর জন্য aktr por akta 3 ট্যাব open হয়ে এর রো-এর (one page have as much data 40) টা প্রোডাক্ট এর নাম, price, rating এর ডেটা দিবে
from playwright.sync_api import sync_playwright
import time

def scrape_multiple_products():
    base_urls = {
        "Kajal": "https://www.flipkart.com/search?q=kajal&page={}",
        "perfume": "https://www.flipkart.com/search?q=perfume&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off={}",
        "Foundation": "https://www.flipkart.com/search?q=foundation&page={}"
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        )

        results = []

        # Create one tab per product category
        tabs = {}
        for name, url in base_urls.items():
            page = context.new_page()
            tabs[name] = page
            print(f"Opened tab for: {name}")

        # Loop through each category tab
        for name, page in tabs.items():
            print(f"\n{'='*80}")
            print(f"🔍 Scraping Category: {name}")
            print(f"{'='*80}\n")

            for page_num in range(1, 3):  # scrape 2 pages
                search_url = base_urls[name].format(page_num)
                print(f"\n➡️ Opening {name} | Page {page_num}: {search_url}")
                page.goto(search_url, wait_until="domcontentloaded")
                page.wait_for_timeout(3000)

                # Scroll down to load all products
                print("Scrolling to load all products...")
                last_height = 0
                while True:
                    page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
                    time.sleep(1.5)
                    new_height = page.evaluate("document.body.scrollHeight")
                    if new_height == last_height:
                        break
                    last_height = new_height

                # Wait for product containers
                try:
                    page.wait_for_selector("._75nlfW", timeout=10000)
                except:
                    print(" No product grid found on this page.")
                    continue

                product_rows = page.locator("._75nlfW")
                row_count = product_rows.count()
                print(f"Found {row_count} product rows on {name} page {page_num}.\n")

                # Extract all product divs
                for row_index in range(row_count):
                    row = product_rows.nth(row_index)
                    product_divs = row.locator(":scope > div")
                    product_count = product_divs.count()

                    for i in range(product_count):
                        try:
                            product = product_divs.nth(i)

                            # Title and image
                            img_el = product.locator("img")
                            image_link = img_el.nth(0).get_attribute("src")
                            title = img_el.nth(0).get_attribute("alt")

                            if not title:
                                continue

                            # Product link
                            link_el = product.locator("a")
                            product_link = link_el.nth(0).get_attribute("href")
                            full_link = (
                                f"https://www.flipkart.com{product_link}"
                                if product_link else "N/A"
                            )

                            # Price
                            price_el = product.locator("div:has-text('₹')")
                            price = (
                                price_el.nth(-1).inner_text().strip()
                                if price_el.count() > 0 else "N/A"
                            )

                            # Rating
                            rating_el = product.locator(".XQDdHH")
                            rating = (
                                rating_el.inner_text()
                                if rating_el.count() > 0 else "N/A"
                            )

                            results.append({
                                "category": name,
                                "page": page_num,
                                "title": title,
                                "price": price,
                                "rating": rating,
                                "image_link": image_link,
                                "product_link": full_link
                            })

                            print(f"[{name} | Page {page_num}] {title}")
                            print(f"Price: {price} | Rating: {rating}")
                            print("-" * 70)

                        except Exception as e:
                            print(f"Error on {name} product {i+1}: {e}")

            print(f"\n✅ Finished scraping {name} category.\n")

        browser.close()
        print(f"\n Scraping Completed! Total products collected: {len(results)}")
        return results


if __name__ == "__main__":
    products = scrape_multiple_products()
