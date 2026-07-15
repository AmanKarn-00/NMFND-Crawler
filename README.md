# Nepali Multimodal Fake News Dataset (NMFND)

A toolkit for crawling, scraping, and managing real and fake news in Nepali to build a multimodal dataset for research.

## Features
- Crawls prominent Nepali news portals (e.g., OnlineKhabar, Setopati) for real news.
- Synthesizes fake news entries using self-sampling and datasets from Hugging Face.
- Stores news text and images in a local SQLite database (`data/news.db`).

## Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the crawler to discover URLs:
   ```bash
   python -m crawler.discover
   ```
4. Run the database/fake news synthesis:
   ```bash
   python -m crawler.hf_fake_news
   ```
   
## Data Structure
The `data/` folder is gitignored. The database is saved at `data/news.db` and images are saved to `data/images/real/` and `data/images/fake/`.
