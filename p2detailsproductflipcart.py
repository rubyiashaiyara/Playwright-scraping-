
## এই কোডটি 1 প্রডাক্টের পেজ ট্যাবে খুলে, সব পেজ স্ক্রল করে লোড করে(like 40 product for one page) product data name,price,rating নেয়।

from playwright.sync_api import sync_playwright
import time

def scrape_foundation_products():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        )
        page = context.new_page()
        results = []

        # Loop through 2 pages
        for page_num in range(1, 3):
            print(f"\n{'=' * 70}")
            print(f"  Scraping Foundation Products | Page {page_num}")
            print(f"{'=' * 70}\n")

            search_url = (
                f"https://www.flipkart.com/search?q=foundation"
                f"&otracker=search&otracker1=search&marketplace=FLIPKART"
                f"&as-show=on&as=off&page={page_num}"
            )
            page.goto(search_url, wait_until="domcontentloaded")
            page.wait_for_timeout(3000)

            # Scroll to load all products
            print("Scrolling to load products...")
            last_height = 0
            while True:
                page.evaluate("window.scrollBy(0, document.body.scrollHeight)")
                time.sleep(1.5)
                new_height = page.evaluate("document.body.scrollHeight")
                if new_height == last_height:
                    break
                last_height = new_height

            # Wait for product containers
            page.wait_for_selector("._75nlfW", timeout=10000)
            product_rows = page.locator("._75nlfW")
            row_count = product_rows.count()
            total_products = 0

            print(f"Found {row_count} product rows on page {page_num}. Extracting...\n")

            for row_index in range(row_count):
                row = product_rows.nth(row_index)
                product_divs = row.locator(":scope > div")
                product_count = product_divs.count()
                total_products += product_count

                for i in range(product_count):
                    try:
                        product = product_divs.nth(i)

                        # Title and image
                        product_img = product.locator("img")
                        image_link = product_img.nth(0).get_attribute("src")
                        title = product_img.nth(0).get_attribute("alt")

                        # Product link
                        product_link = product.locator("a").nth(0).get_attribute("href")

                        # Price
                        price_el = product.locator("div:has-text('₹')")
                        price = (
                            price_el.nth(-1).inner_text().strip()
                            if price_el.count() > 0
                            else "N/A"
                        )

                        # Rating
                        rating_el = product.locator(".XQDdHH")
                        rating = (
                            rating_el.inner_text()
                            if rating_el.count() > 0
                            else "N/A"
                        )

                        if not title:
                            continue

                        results.append(
                            {
                                "page": page_num,
                                "title": title,
                                "price": price,
                                "rating": rating,
                                "image_link": image_link,
                                "product_link": (
                                    f"https://www.flipkart.com{product_link}"
                                    if product_link
                                    else "N/A"
                                ),
                            }
                        )

                        print(f"[Page {page_num}] Product {len(results)}: {title}")
                        print(f"Price: {price}")
                        print(f"Rating: {rating}")
                        print("-" * 70)

                    except Exception as e:
                        print(f"Error extracting product {i+1} in row {row_index+1}: {e}")

            print(f"≈ Found {total_products} product cards on page {page_num}.\n")

        browser.close()
        print(f"\n✅ Scraping completed! Total products collected: {len(results)}")
        return results


if __name__ == "__main__":
    products = scrape_foundation_products()
