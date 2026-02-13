"""Advanced scraper — scrapes quotes.toscrape.com with pagination, retries, and rate limiting."""

import argparse
import csv
import json
import random
import sys
import time

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/page/{}/"

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64; rv:121.0) Gecko/20100101 Firefox/121.0",
]

MAX_RETRIES = 3


def fetch_with_retry(url, retries=MAX_RETRIES):
    """Fetch a URL with retry logic and user-agent rotation."""
    for attempt in range(1, retries + 1):
        headers = {"User-Agent": random.choice(USER_AGENTS)}
        try:
            resp = requests.get(url, headers=headers, timeout=15)
            resp.raise_for_status()
            return resp
        except requests.RequestException as e:
            if attempt == retries:
                raise
            wait = 2 ** attempt
            print(f"    Retry {attempt}/{retries} after {wait}s: {e}")
            time.sleep(wait)


def scrape_page(page_num):
    """Scrape a single page of quotes."""
    url = BASE_URL.format(page_num)
    resp = fetch_with_retry(url)
    soup = BeautifulSoup(resp.text, "lxml")

    quotes = []
    for div in soup.select("div.quote"):
        text = div.select_one("span.text").text.strip("\u201c\u201d")
        author = div.select_one("small.author").text.strip()
        tags = [tag.text.strip() for tag in div.select("a.tag")]
        quotes.append({
            "quote": text,
            "author": author,
            "tags": ", ".join(tags),
        })

    has_next = soup.select_one("li.next") is not None
    return quotes, has_next


def main():
    parser = argparse.ArgumentParser(description="Scrape quotes with pagination, retries, and rate limiting")
    parser.add_argument("--pages", type=int, default=0, help="Max pages to scrape (0 = all, default: all)")
    parser.add_argument("--tag", help="Filter quotes containing this tag")
    parser.add_argument("--output", default="output/listings", help="Output file path without extension")
    parser.add_argument("--format", choices=["csv", "json"], default="csv", help="Output format (default: csv)")
    parser.add_argument("--delay", type=float, default=0.5, help="Delay between requests in seconds (default: 0.5)")
    args = parser.parse_args()

    all_quotes = []
    page = 1
    max_pages = args.pages if args.pages > 0 else 999

    while page <= max_pages:
        print(f"  [{page}] Scraping...", end=" ")
        try:
            quotes, has_next = scrape_page(page)
        except requests.RequestException as e:
            print(f"FAILED: {e}")
            break

        if args.tag:
            quotes = [q for q in quotes if args.tag.lower() in q["tags"].lower()]

        all_quotes.extend(quotes)
        print(f"{len(quotes)} quotes")

        if not has_next:
            break
        page += 1
        time.sleep(args.delay)

    if not all_quotes:
        print("No quotes scraped.")
        sys.exit(1)

    outfile = f"{args.output}.{args.format}"
    if args.format == "csv":
        with open(outfile, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=all_quotes[0].keys())
            writer.writeheader()
            writer.writerows(all_quotes)
    else:
        with open(outfile, "w", encoding="utf-8") as f:
            json.dump(all_quotes, f, indent=2, ensure_ascii=False)

    print(f"\nDone — {len(all_quotes)} quotes saved to {outfile}")
    print(f"  Features used: user-agent rotation, retry logic, rate limiting ({args.delay}s delay)")


if __name__ == "__main__":
    main()
