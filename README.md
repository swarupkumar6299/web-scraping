# 🩺 Vital Records Web Scraper

This project extracts doctor information from the U.S. News hospital listing page for:

**Brigham and Women's Hospital (Massachusetts)**  
🔗 https://health.usnews.com/best-hospitals/area/ma/brigham-and-womens-hospital-6140215/doctors

---

## ✅ Features

- Extracts doctor names, specialties, years of experience, address, city, state, zip, and phone number.
- Saves output in multiple formats:
  - `CSV`
  - `XLSX`
  - `JSON` *(optional)*
- Screenshot and page debug for verification.

---

## 📦 Tech Stack

- Python 3.10+
- `pandas` for data handling
- `playwright` for browser automation *(dynamic content)*
- `asyncio` for asynchronous scraping

---

## ⚙️ Setup Instructions

```bash
# Step 1: Clone or download the repo
cd vital-scraper

# Step 2: Create virtual environment
python -m venv scraper
scraper\Scripts\activate

# Step 3: Install dependencies
pip install -r requirements.txt

# Step 4: Run scraper (optional: if site allows)
python scraper.py




---

## 📌 Optional Additions

You can also add:
- `📊 Sample data preview` using Markdown tables
- Screenshots (`/screenshots/page_1.png`)
- A short demo GIF (if you have one)

---

Let me know if you want me to **generate this README as a `.md` file** for direct use — I’ll do that in one click.
