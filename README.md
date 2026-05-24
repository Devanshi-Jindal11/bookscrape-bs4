# Books To Scrape - Web Scraper

A Python web scraping project that extracts book details from the Books To Scrape website using BeautifulSoup and Requests. The scraped data is exported to a CSV file using Pandas.

## Features

- Scrapes data from all 50 pages
- Extracts:
  - Book Title
  - Price
  - Availability
  - Star Rating
- Handles multi-page scraping
- Exports data to CSV format

## Technologies Used

- Python
- BeautifulSoup4
- Requests
- Pandas
- lxml

## Installation

Clone the repository:

```bash
git clone <your-repo-link>
```

Move into the project folder:

```bash
cd bookscrape-bs4
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python books_scrapper.py
```

## Output

The scraper generates:

```bash
books_info.csv
```

## Website Used

https://books.toscrape.com/

## Learning Outcomes

- Web scraping with BeautifulSoup
- HTML inspection
- Pagination handling
- Data extraction
- CSV export using Pandas
