import os
import json

FILENAME = "movies.json"

def loadMovies():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r", encoding="utf-8") as f:
        return json.load(f)

def saveMovies(movies):
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(movies, f, indent=2)

def addMovies(movies):
    title = input("Enter the movie name: ").strip().lower()

    if any(movie["title"].lower() == title for movie in movies):
        print("Movie already exists.")
        return

    genre = input("Enter the movie genre: ").strip().lower()

    try:
        rating = float(input("Enter the rating (0-10): "))
        if not (0 <= rating <= 10):
            raise ValueError
    except ValueError:
        print("Please enter a valid number between 0 and 10.")
        return

    movies.append({"title": title, "genre": genre, "rating": rating})
    saveMovies(movies)
    print("Movie added.")

def searchMovie(movies):
    term = input("Enter the title or genre to search: ").strip().lower()
    results = [
        movie for movie in movies
        if term in movie['title'].lower() or term in movie['genre'].lower()
    ]

    if not results:
        print("No matching results.")
        return

    print(f"Found {len(results)} result(s):")
    for movie in results:
        print(f"{movie['title']} -- {movie['genre']} -- {movie['rating']}")

def viewMovies(movies):
    if not movies:
        print("No movies in the database.")
        return

    print("-" * 30)
    for movie in movies:
        print(f"{movie['title']} -- {movie['genre']} -- {movie['rating']}")
    print("-" * 30)

def runMovieDb():
    movies = loadMovies()

    while True:
        print("\nMyMovieDB Menu")
        print("1. Add movie")
        print("2. View all movies")
        print("3. Search movie")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        match choice:
            case "1":
                addMovies(movies)
            case "2":
                viewMovies(movies)
            case "3":
                searchMovie(movies)
            case "4":
                print("Exiting MyMovieDB.")
                break
            case _:
                print("Please enter a valid choice (1-4).")

runMovieDb()
