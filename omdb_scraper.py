# omdb_scraper.py

import requests
import time
import json
from typing import List, Dict

API_KEY = "b6674ee8"
BASE_URL = "http://www.omdbapi.com/"

# Rate limiting config
REQUEST_DELAY = 0.2  # seconds between requests (~5 req/sec safe)


def fetch_movie_by_id(imdb_id: str) -> Dict:
    """Fetch full movie data using IMDb ID"""
    params = {
        "apikey": API_KEY,
        "i": imdb_id,
        "plot": "full"
    }
    response = requests.get(BASE_URL, params=params)
    time.sleep(REQUEST_DELAY)

    if response.status_code == 200:
        data = response.json()
        if data.get("Response") == "True":
            return data
    return {}


def search_movies(query: str, max_pages: int = 5) -> List[str]:
    """Search movies and return list of IMDb IDs"""
    imdb_ids = []

    for page in range(1, max_pages + 1):
        params = {
            "apikey": API_KEY,
            "s": query,
            "type": "movie",
            "page": page
        }

        response = requests.get(BASE_URL, params=params)
        time.sleep(REQUEST_DELAY)

        if response.status_code != 200:
            continue

        data = response.json()

        if data.get("Response") == "False":
            break

        for item in data.get("Search", []):
            imdb_ids.append(item.get("imdbID"))

    return imdb_ids


def scrape_movies(query: str, max_pages: int = 5) -> List[Dict]:
    """Main function to scrape movie data"""
    print(f"Searching movies for query: {query}")

    imdb_ids = search_movies(query, max_pages)
    print(f"Found {len(imdb_ids)} movies")

    movies_data = []

    for idx, imdb_id in enumerate(imdb_ids):
        print(f"Fetching {idx + 1}/{len(imdb_ids)}: {imdb_id}")
        movie = fetch_movie_by_id(imdb_id)

        if movie:
            movies_data.append(movie)

    return movies_data


def save_to_json(data: List[Dict], filename: str = "movies.json"):
    """Save data to JSON file"""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"Data saved to {filename}")


if __name__ == "__main__":
    query = "batman"  # change as needed
    max_pages = 3

    movies = scrape_movies(query, max_pages)
    save_to_json(movies)