def greet(name):
    return f"Welcome to Git and GitHub, {name}!"

print(greet("Developer"))
print("Hello, Python!")
print("I am learning AI and Machine Learning.")

# 2026 Bollywood top 10 — replace grosses with verified box-office data
movies = [
    {"title": "TBD", "gross_crore": 0},
]

top_movies = sorted(movies, key=lambda movie: movie["gross_crore"], reverse=True)[:10]

print("Top 10 Bollywood Movies of 2026 by Gross Income")
for rank, movie in enumerate(top_movies, start=1):
    print(f"{rank}. {movie['title']} - ₹{movie['gross_crore']:,.2f} crore")

# Replace these placeholders with verified 2026 Netflix viewing-hour data.
netflix_movies = [
    {"title": "Movie title 1", "hours_viewed": 0},
    {"title": "Movie title 2", "hours_viewed": 0},
]

top_netflix_movies = sorted(
    netflix_movies,
    key=lambda movie: movie["hours_viewed"],
    reverse=True,
)[:10]

print("Top Netflix Movies of 2026 by Viewing Hours")
for rank, movie in enumerate(top_netflix_movies, start=1):
    print(f"{rank}. {movie['title']} - {movie['hours_viewed']:,} hours")