import requests

API_KEY = "d50598a572f3d4a1c0db4061988673fc"

def fetch_poster(movie_title):
    try:
        url = (
            "https://api.themoviedb.org/3/search/movie"
            f"?api_key={API_KEY}&query={movie_title}"
        )

        response = requests.get(url, timeout=10)
        data = response.json()

        # SAFETY CHECKS
        if "results" not in data or len(data["results"]) == 0:
            return None

        poster_path = data["results"][0].get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path

        return None

    except Exception as e:
        print("Poster fetch failed:", e)
        return None
