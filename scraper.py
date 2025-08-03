import asyncio
import pandas as pd
from playwright.async_api import async_playwright

BASE_URL = "https://health.usnews.com/best-hospitals/area/ma/brigham-and-womens-hospital-6140215/doctors"
doctor_data = []

async def scrape_page(page_num, page):
    url = f"{BASE_URL}?page={page_num}"
    print(f"🔍 Scraping: {url}")
    try:
        await page.goto(url, timeout=60000, wait_until='domcontentloaded')
        await page.wait_for_timeout(5000)

        # Optional: take a screenshot to debug
        await page.screenshot(path=f"page_{page_num}.png", full_page=True)
        print(f"📸 Saved screenshot: page_{page_num}.png")

        cards = await page.locator('div[data-testid="ProviderCard"]').all()
        print(f"📦 Found {len(cards)} doctor cards")

        if not cards:
            return False  # No more doctor cards = stop scraping

        for card in cards:
            try:
                name = await card.locator("h3").inner_text()
                specialty = await card.locator('div.css-166g75e').inner_text()
                experience = await card.locator('div.css-1z1z2kz').inner_text()
                address = await card.locator('div[data-testid="provider-address"]').inner_text()

                doctor_data.append({
                    "Full Name": name.strip(),
                    "Specialty": specialty.strip(),
                    "Years of Experience": experience.strip(),
                    "Practice Address": address.strip(),
                    "Page": page_num
                })
            except Exception as e:
                print(f"⚠️ Error parsing card: {e}")

        return True

    except Exception as e:
        print(f"❌ Failed to load page {page_num}: {e}")
        return False

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=["--disable-http2"]
        )
        context = await browser.new_context(
    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/115.0",
    viewport={"width": 1280, "height": 800},
    locale="en-US"
    )

        page = await context.new_page()

        page_num = 1
        while True:
            success = await scrape_page(page_num, page)
            if not success:
                break
            page_num += 1

        await browser.close()

    # Save data to Excel
    import pandas as pd

# Load existing CSV file
df = pd.read_csv("doctors.csv")  # Change filename if needed

print("📊 Original data shape:", df.shape)

# Drop rows where 'Full Name' or 'Phone' is missing
df_cleaned = df.dropna(subset=['Full Name'])  # Only name required, you can add 'Phone' if needed


print("🧹 After cleaning:", df_cleaned.shape)

# Export to CSV
df_cleaned.to_csv("cleaned_doctors.csv", index=False)

df_cleaned = df_cleaned[['Full Name', 'Specialty', 'Phone']]



print("✅ Saved as cleaned_doctors.csv, cleaned_doctors.xlsx, and cleaned_doctors.json")




if __name__ == "__main__":
    asyncio.run(main())
