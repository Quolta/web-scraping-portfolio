# Advanced Data Scraper

Scrapes structured data with automatic pagination, retry logic, user-agent rotation, and configurable rate limiting.

## Quick Start

```bash
pip install requests beautifulsoup4 lxml
python scraper.py --format csv
python scraper.py --tag "love" --format json
```

## CLI Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--pages` | `0` (all) | Max pages to scrape (0 = scrape all) |
| `--tag` | none | Filter results by tag/category |
| `--output` | `output/listings` | Output file path (without extension) |
| `--format` | `csv` | Output format: `csv` or `json` |
| `--delay` | `0.5` | Delay between requests in seconds |

## Advanced Features

- **Automatic pagination** — follows next-page links until no more pages
- **Retry logic** — retries failed requests up to 3 times with exponential backoff
- **User-agent rotation** — cycles through browser user-agents to avoid blocks
- **Rate limiting** — configurable delay between requests (default 0.5s)

## Sample Output

| quote | author | tags |
|-------|--------|------|
| The world as we have created it is a process of our thinking... | Albert Einstein | change, deep-thoughts, thinking, world |
| It is our choices, Harry, that show what we truly are... | J.K. Rowling | abilities, choices |

## License

MIT
