# Web Scraping Portfolio

Custom Python scrapers that extract structured data from websites and deliver clean CSV/JSON output.

## Scrapers

| Scraper | What it does | Features |
|---------|-------------|----------|
| [ecommerce-scraper](./ecommerce-scraper/) | Product catalog data (titles, prices, ratings) | Pagination, CLI flags |
| [jobs-scraper](./jobs-scraper/) | Job listings (titles, companies, locations) | Keyword + location filtering |
| [realestate-scraper](./realestate-scraper/) | Structured data extraction with advanced features | Retry logic, user-agent rotation, rate limiting |

## Setup

```bash
pip install requests beautifulsoup4 lxml
```

Each scraper is self-contained — `cd` into any directory and run `python scraper.py --help`.

## Output Formats

All scrapers support `--format csv` and `--format json`. Sample outputs are included in each scraper's `output/` folder.

## Need data scraped?

I build custom scrapers for any publicly accessible website. Reach out if you need:
- Product catalogs, pricing data, competitor analysis
- Job listings, directories, lead lists
- Any structured data from the web

**Contact:** DM on Reddit or open an issue here.
