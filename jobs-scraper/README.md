# Job Listings Scraper

Scrapes job postings (title, company, location, date, apply link) with optional keyword and location filtering.

## Quick Start

```bash
pip install requests beautifulsoup4 lxml
python scraper.py --format csv
python scraper.py --keyword "Python" --location "Remote"
```

## CLI Flags

| Flag | Default | Description |
|------|---------|-------------|
| `--keyword` | none | Filter jobs by keyword in title |
| `--location` | none | Filter jobs by location |
| `--output` | `output/jobs` | Output file path (without extension) |
| `--format` | `csv` | Output format: `csv` or `json` |

## Example Queries

```bash
# All jobs
python scraper.py

# Only Python jobs
python scraper.py --keyword "Python" --format json

# Remote positions only
python scraper.py --location "Remote"

# Python jobs in specific location, JSON output
python scraper.py --keyword "Engineer" --location "Portland" --format json
```

## Sample Output

| title | company | location | date_posted | apply_link |
|-------|---------|----------|-------------|------------|
| Senior Python Developer | Payne, Roberts and Davis | Stewartbury, AA | 2021-04-08 | https://... |
| Energy Engineer | Vasquez-Davidson | ## Christopherborough, AA | 2021-04-08 | https://... |

## License

MIT
