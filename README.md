# Adidas Scraper

Python script that scrapes the **Men’s Running Shoes** section on Adidas.  
It pulls product name, price, id and url, and saves them in a JSON file.

---

## Usage

Clone the repo:

```
git clone https://github.com/soroushsohrabi/adidas-Scraper.git
cd adidas-Scraper
```

Install requirements:

```
pip install -r requirements.txt
```

Run:

```
python products-scraper.py
```

---

## Output

Creates `mens_running_shoes.json` with product data, for example:

```json
[
  {
    "id": "HP1234",
    "name": "Adidas Ultraboost",
    "price": "180 USD",
    "url": "https://www.adidas.com/product/..."
  }
]
```
---