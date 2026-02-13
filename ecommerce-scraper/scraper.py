"""E-commerce product scraper — scrapes books.toscrape.com for product data."""

import argparse
import csv
import json
import sys

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

RATING_MAP = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
}


def scrape_page(page_num):
    """Scrape a single page of products."""
    url = BASE_URL.format(page_num)
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "lxml")
    products = []

    for article in soup.select("article.product_pod"):
        title = article.h3.a["title"]
        price = article.select_one(".price_color").text.strip("£Â")
        rating_class = article.select_one(".star-rating")["class"][1]
        rating = RATING_MAP.get(rating_class, 0)
        avail = article.select_one(".availability").text.strip()
        link = "https://books.toscrape.com/catalogue/" + article.h3.a["href"]

        products.append({
            "title": title,
            "price_gbp": float(price),
            "rating": rating,
            "availability": avail,
            "url": link,
        })

    return products


def main():
    parser = argparse.ArgumentParser(description="Scrape product data from books.toscrape.com")
    parser.add_argument("--pages", type=int, default=5, help="Number of pages to scrape (default: 5)")
    parser.add_argument("--output", default="output/products", help="Output file path without extension")
    parser.add_argument("--format", choices=["csv", "json"], default="csv", help="Output format (default: csv)")
    args = parser.parse_args()

    all_products = []
    for page in range(1, args.pages + 1):
        print(f"  Scraping page {page}/{args.pages}...", end=" ")
        try:
            products = scrape_page(page)
            all_products.extend(products)
            print(f"{len(products)} products")
        except requests.RequestException as e:
            print(f"FAILED: {e}")
            continue

    if not all_products:
        print("No products scraped.")
        sys.exit(1)

    outfile = f"{args.output}.{args.format}"
    if args.format == "csv":
        with open(outfile, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=all_products[0].keys())
            writer.writeheader()
            writer.writerows(all_products)
    else:
        with open(outfile, "w", encoding="utf-8") as f:
            json.dump(all_products, f, indent=2, ensure_ascii=False)

    print(f"\nDone — {len(all_products)} products saved to {outfile}")


if __name__ == "__main__":
    main()
