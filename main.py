import requests
import pandas as pd
from datetime import datetime
import time

# ======== Config ========

api_key = "7e4a0489"

movie_titles = [
    "The Shawshank Redemption",
    "The Godfather",
    "The Dark Knight",
    "Pulp Fiction",
    "Fight Club",
    "Inception",
    "The Matrix",
    "Goodfellas",
    "Titanic",
    "Forrest Gump",
    "Avatar",
    "The Avengers",
    "Interstellar",
    "John wick",
    "The Lion King",
    "The Dark Knight Rises",
    "The Prestige",
    "The Social Network",
    "The wolf of Wall Street",
    "Joker"
]

output_file = "movies_data.csv"

# ==========  Extract =============
def extarct_movie_data(title):
    # Fetch movie data from OMDb API for a given title
    url = f"https://www.omdbapi.com/?t={title}&apikey={api_key}"
    response = requests.get(url)
    data = response.json()
    if data.get("Response") == "True":
        return data
    else:
        print(f"Data not found for {title}")
        return None
    
def extract_all_movies(movie_titles):
    # Extract data for all movies in the list
    movie_data = []
    for title in movie_titles:
        print(f"Extracting data for: {title}")
        data = extarct_movie_data(title)
        if data:
            movie_data.append(data)
        time.sleep(1) # to avoid hitting API rate limits
    return movie_data

# ==========  Transform =============
def transform_data(movie_data):
    # Clean and transform raw movie data
    df = pd.DataFrame(movie_data)

    # Keep only important columns
    df = df[[
        "Title", "Year", "Runtime", "Genre", 
        "Director", "Actors", "Language", 
        "Country", "imdbRating"
    ]]

    # Convert Year to integer where possible
    df['Year'] = pd.to_numeric(df['Year'], errors='coerce')

    # Add 'Decade' column
    df['Decade'] = (df['Year'] // 10 * 10).astype('Int64').astype(str) + 's'

    # Clean missing IMDb ratings
    df['imdbRating'] = pd.to_numeric(df['imdbRating'], errors='coerce')
    df["imdbRating"] = df["imdbRating"].fillna(df["imdbRating"].mean())


    # Add Timestamp column
    df['Timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return df

# ==========  Load =============
def load_data(df, output_file):
    # Save the transformed data to a CSV file
    df.to_csv(output_file, index=False)
    print(f"Data successfully loaded to {output_file}")

# ========== ETL Process =============
def etl_process():
    # Complate ETL process
    print("Starting ETL process...\n")

    # Extract
    movie_data = extract_all_movies(movie_titles)

    # Transform
    df = transform_data(movie_data)

    # Load
    load_data(df, output_file)

    print("\n ETL process completed successfully.")

if __name__ == "__main__":
    etl_process()