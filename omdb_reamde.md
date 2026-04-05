# 🎬 OMDb Movie Scraper

A Python-based scraper that collects movie data from the OMDb API and stores it in JSON format.

---

## 🚀 Features

- Fetches complete movie details (including full plot)
- Supports pagination
- Built-in rate limiting to avoid API throttling
- Clean JSON output
- Simple and extensible code

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <your-repo-folder>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 API Key

This project uses the OMDb API.

Your API key is already integrated into the script.

If you want to replace it, modify:

```python
API_KEY = "your_api_key_here"
```

Get a key from:
http://www.omdbapi.com/apikey.aspx

---

## ▶️ Usage

Run the script:

```bash
python omdb_scraper.py
```

---

## ⚙️ Configuration

You can modify:

```python
query = "batman"     # Search keyword
max_pages = 3         # Number of pages to scrape
REQUEST_DELAY = 0.2   # Rate limiting
```

---

## 📄 Output

The script generates:

```
movies.json
```

Each movie contains:

- Title
- Year
- Rated
- Released
- Runtime
- Genre
- Director
- Writer
- Actors
- Plot (full)
- Language
- Country
- Awards
- Poster URL
- Ratings (IMDb, Rotten Tomatoes, etc.)
- Metascore
- IMDb rating & votes
- BoxOffice
- Production
- Website

---

## ⚠️ Notes

- OMDb API has request limits depending on your plan
- Increase `REQUEST_DELAY` if you hit rate limits
- For large-scale scraping, consider:
  - Retry logic
  - Caching
  - Async requests

---

## 🛠 Future Improvements

- Async scraping for speed
- Database storage (MongoDB/PostgreSQL)
- Retry with exponential backoff
- CLI arguments support

---

## 📜 License

This project is for educational purposes.
