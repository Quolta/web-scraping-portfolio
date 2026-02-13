# E-commerce Product Scraper

Scrapes product data (title, price, rating, availability) from book catalog pages and delivers clean CSV or JSON output.

## Quick Start

```bash
pip install requests beautifulsoup4 lxml
python scraper.py --pages 5 --format csv
```

## CLI Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--pages` | 5 | Number of catalog pages to scrape |
| `--output` | `output/products` | Output file path (without extension) |
| `--format` | `csv` | Output format: `csv` or `json` |

## Sample Output

| title | price_gbp | rating | availability | url |
|-------|-----------|--------|-------------|-----|
| A Light in the Attic | 51.77 | 3 | In stock | https://books.toscrape.com/catalogue/... |
| Tipping the Velvet | 53.74 | 1 | In stock | https://books.toscrape.com/catalogue/... |
| Soumission | 50.10 | 1 | In stock | https://books.toscrape.com/catalogue/... |

## License

MIT
