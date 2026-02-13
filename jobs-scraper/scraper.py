"""Job listings scraper — scrapes realpython.github.io/fake-jobs for job posting data."""

import argparse
import csv
import json
import sys

import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"


def scrape_jobs(keyword=None, location=None):
    """Scrape job listings, optionally filtering by keyword/location."""
    resp = requests.get(URL, timeout=15)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "lxml")
    jobs = []

    for card in soup.select("div.card-content"):
        title = card.select_one("h2.title").text.strip()
        company = card.select_one("h3.subtitle").text.strip()
        loc = card.select_one("p.location").text.strip()
        date = card.select_one("time").text.strip() if card.select_one("time") else ""
        link_tag = card.find_next("a", string="Apply")
        apply_link = link_tag["href"] if link_tag else ""

        if keyword and keyword.lower() not in title.lower():
            continue
        if location and location.lower() not in loc.lower():
            continue

        jobs.append({
            "title": title,
            "company": company,
            "location": loc,
            "date_posted": date,
            "apply_link": apply_link,
        })

    return jobs


def main():
    parser = argparse.ArgumentParser(description="Scrape job listings from fake-jobs board")
    parser.add_argument("--keyword", help="Filter jobs by keyword in title")
    parser.add_argument("--location", help="Filter jobs by location")
    parser.add_argument("--output", default="output/jobs", help="Output file path without extension")
    parser.add_argument("--format", choices=["csv", "json"], default="csv", help="Output format (default: csv)")
    args = parser.parse_args()

    print("  Scraping job listings...", end=" ")
    try:
        jobs = scrape_jobs(args.keyword, args.location)
    except requests.RequestException as e:
        print(f"FAILED: {e}")
        sys.exit(1)

    if not jobs:
        print("No matching jobs found.")
        sys.exit(1)

    print(f"{len(jobs)} jobs found")

    if args.keyword:
        print(f"  Filtered by keyword: '{args.keyword}'")
    if args.location:
        print(f"  Filtered by location: '{args.location}'")

    outfile = f"{args.output}.{args.format}"
    if args.format == "csv":
        with open(outfile, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=jobs[0].keys())
            writer.writeheader()
            writer.writerows(jobs)
    else:
        with open(outfile, "w", encoding="utf-8") as f:
            json.dump(jobs, f, indent=2, ensure_ascii=False)

    print(f"\nDone — {len(jobs)} jobs saved to {outfile}")


if __name__ == "__main__":
    main()
