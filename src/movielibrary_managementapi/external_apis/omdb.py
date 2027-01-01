import httpx

from core.exceptions import RatingLookupError
from core.config import settings


def fetch_rating(title: str, release_year: int) -> float | None:
    
    try:
        response = httpx.get(
            "https://www.omdbapi.com",
            params={
                "apikey": settings.omdb_api_key.get_secret_value(),
                "t": title,
                "y": release_year
            },
            timeout=5
        )
    except httpx.HTTPError as e:
        #The name will vary with the cause, for example ConnectTimeout, ReadTimeout or ConnectError.
        raise RatingLookupError(f"OMDb  request failed: {type(e).__name__}")
    
    if response.status_code != 200:
        raise RatingLookupError(f"OMDb returned status {response.status_code}.")
    
    try:
        data = response.json()
    except ValueError:
        raise RatingLookupError("OMDb reply wasn't a valid JSON.")
    
    if data["Response"] == "False":
        if data["Error"] == "Movie not found!":
            return None
        raise RatingLookupError(data["Error"])
        
    if data["imdbRating"] == "N/A":
        return None
    
    return float(data["imdbRating"])