import os
import pandas as pd
import requests
import time
from dotenv import load_dotenv
from tqdm import tqdm

# Load environment variables from .env file
load_dotenv()

# Get your API key from the environment variable
API_KEY = os.getenv('TMDB_API_KEY')

if not API_KEY:
    raise ValueError("TMDB_API_KEY not found. Please set it in your .env file.")

# --- Function to get a list of top-rated movie IDs ---
def get_top_rated_movie_ids(pages=10):
    """Fetches a list of movie IDs from the TMDB top_rated endpoint."""
    movie_ids = []
    
    # Progress bar for fetching top-rated movie IDs
    for page in tqdm(range(1, pages + 1), desc="Fetching top-rated movie IDs", unit="page"):
        url = f"https://api.themoviedb.org/3/movie/top_rated?api_key={API_KEY}&language=en-US&page={page}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            for movie in data['results']:
                movie_ids.append(movie['id'])
        else:
            print(f"Error fetching top-rated page {page}: {response.status_code}")
        time.sleep(0.5) # Be respectful of the API rate limits
    return movie_ids

# --- Function to get a list of popular movie IDs ---
def get_popular_movie_ids(pages=10):
    """Fetches a list of movie IDs from the TMDB popular endpoint."""
    movie_ids = []
    
    # Progress bar for fetching popular movie IDs
    for page in tqdm(range(1, pages + 1), desc="Fetching popular movie IDs", unit="page"):
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=en-US&page={page}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            for movie in data['results']:
                movie_ids.append(movie['id'])
        else:
            print(f"Error fetching popular page {page}: {response.status_code}")
        time.sleep(0.5) # Be respectful of the API rate limits
    return movie_ids

# --- Function to get details for a single movie ---
def get_movie_details(movie_id):
    """Fetches detailed information for a specific movie ID."""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error fetching details for movie ID {movie_id}: {response.status_code}")
        return None

# --- Main Script Execution ---

print("Starting data retrieval from TMDB API...")

# 1. Get both top-rated and popular movie IDs
print("Fetching top-rated movies...")
top_rated_ids = get_top_rated_movie_ids(pages=50)
print(f"Found {len(top_rated_ids)} top-rated movie IDs.")

print("\nFetching popular movies...")
popular_ids = get_popular_movie_ids(pages=50)
print(f"Found {len(popular_ids)} popular movie IDs.")

# Combine and remove duplicates
all_movie_ids = list(set(top_rated_ids + popular_ids))
print(f"Total unique movie IDs to process: {len(all_movie_ids)}")

# 2. Loop through IDs to get details for each movie
all_movie_data = []
movies_with_financial_data = 0

# Progress bar for fetching movie details
for movie_id in tqdm(all_movie_ids, desc="Fetching movie details", unit="movie"):
    details = get_movie_details(movie_id)
    if details:
        # Add a source field to track whether it came from top-rated, popular, or both
        details['source_top_rated'] = movie_id in top_rated_ids
        details['source_popular'] = movie_id in popular_ids
        
        # We only want movies with budget and revenue data for our financial analysis
        if details['budget'] > 0 and details['revenue'] > 0:
            all_movie_data.append(details)
            movies_with_financial_data += 1
    time.sleep(0.5) # Continue to be respectful of rate limits

print(f"\nSuccessfully fetched details for {len(all_movie_data)} movies with financial data.")

# 3. Convert the list of dictionaries to a pandas DataFrame
df = pd.DataFrame(all_movie_data)
print("Data converted to pandas DataFrame.")

# 4. Save the raw data to a CSV file
raw_data_path = './data/00_raw/raw_tmdb_movies.csv'
os.makedirs(os.path.dirname(raw_data_path), exist_ok=True)
df.to_csv(raw_data_path, index=False)

print(f"Raw data successfully saved to: {raw_data_path}")
print("Stage 2: Data Retrieval is complete!")