
#3 প্রোডাক্ট এর জন্য 3 ট্যাব open হয়ে এর রো-এর (one page have as much data 40) টা প্রোডাক্ট এর নাম, price, rating এর ডেটা দিবে
import asyncio
import csv
from playwright.async_api import async_playwright


# ---------------------------
# Scrape one category in one tab
# ---------------------------
async def scrape_category(context, category_name, base_url):
    page = await context.new_page()
    results = []

    print(f"\n Starting scrape for {category_name}")

    for page_num in range(1, 4):  # Scrape first 3 pages
        print(f"\n🔹 {category_name} | Page {page_num}")

        url = base_url.format(page_num)
        await page.goto(url, wait_until="domcontentloaded")
        await page.wait_for_timeout(3000)

        # Scroll down to load all products
        print("Scrolling to load all products...")
        last_height = await page.evaluate("document.body.scrollHeight")
        while True:
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(1.2)
            new_height = await page.evaluate("document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

        # Wait for product rows
        await page.wait_for_selector("._75nlfW", timeout=10000)
        product_rows = page.locator("._75nlfW")
        row_count = await product_rows.count()
        total_products = 0

        print(f"Found {row_count} product rows on page {page_num}. Extracting...\n")

        # Loop through each row and product card
        for row_index in range(row_count):
            row = product_rows.nth(row_index)
            product_divs = row.locator(":scope > div")
            product_count = await product_divs.count()
            total_products += product_count

            for i in range(product_count):
                try:
                    product = product_divs.nth(i)

                    # Image + title
                    image_el = product.locator("img").nth(0)
                    image_link = await image_el.get_attribute("src")
                    title = await image_el.get_attribute("alt")

                    if not title:
                        continue

                    # Product link
                    link_el = product.locator("a").nth(0)
                    product_link = await link_el.get_attribute("href")

                    # Price
                    price_el = product.locator("div:has-text('₹')")
                    price_count = await price_el.count()
                    price = (
                        await price_el.nth(price_count - 1).inner_text()
                        if price_count > 0
                        else "N/A"
                    )
                    price = price.strip()

                    # Rating
                    rating_el = product.locator(".XQDdHH")
                    rating = (
                        await rating_el.inner_text()
                        if await rating_el.count() > 0
                        else "N/A"
                    )

                    results.append(
                        {
                            "Category": category_name,
                            "Page": page_num,
                            "Title": title,
                            "Price": price,
                            "Rating": rating,
                            "Image": image_link,
                            "Product Link": f"https://www.flipkart.com{product_link}"
                            if product_link
                            else "N/A",
                        }
                    )

                    print(f"[{category_name}] Page {page_num} | {title[:60]}...")

                except Exception as e:
                    print(f"Error on {category_name} item {i+1}: {e}")
                    continue

        print(f"≈ {category_name} | Page {page_num} | Found {total_products} products\n")

    await page.close()
    print(f" Finished scraping {category_name} | Total: {len(results)} products\n")
    return results


# ---------------------------
# Run 3 tabs simultaneously
# ---------------------------
async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False, slow_mo=50)
        context = await browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
        )

        base_urls = {
            "Kajal": "https://www.flipkart.com/search?q=kajal&page={}",
            "perfume": "https://www.flipkart.com/search?q=perfume&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off={}",
            "Foundation": "https://www.flipkart.com/search?q=foundation&page={}",
        }

        #  Run 3 categories (3 tabs) at the same time
        results_per_category = await asyncio.gather(
            *[scrape_category(context, name, url) for name, url in base_urls.items()]
        )

        # Combine all results
        all_results = [r for cat in results_per_category for r in cat]

        if all_results:
            filename = "flipkart_beauty_products.csv"
            with open(filename, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=all_results[0].keys())
                writer.writeheader()
                writer.writerows(all_results)
            print(f"\n All data saved to {filename}")

        await browser.close()


# Run the scraper
asyncio.run(main())
