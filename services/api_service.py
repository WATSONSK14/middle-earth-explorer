import requests
from flask import current_app

BASE_URL = "https://the-one-api.dev/v2"
movies_cache = {}
character_cache = {}

def _get(endpoint, params=None):

    headers = {
        "Authorization" : f"Bearer {current_app.config['API_KEY']}"
    }

    try:
        response = requests.get(BASE_URL + endpoint, headers=headers, params=params)
        response.raise_for_status()
        return response.json().get("docs", [])
    except requests.exceptions.HTTPError:
        return []


#Book
def get_books():
    return _get("/book")

def get_book_by_id(book_id):
    return _get(f"/book/{book_id}/chapter")

#Movies

def get_movies():
    movies = _get("/movie")
    
    for movie in movies:
        movies_cache[movie["_id"]] = movie["name"]

    return movies

def get_movie_by_id(movie_id):
    movies = _get(f"/movie/{movie_id}")

    return movies[0] if movies else None

def get_movies_quote(movie_id):

    if not movies_cache:
        get_movies()
    if not character_cache:
        get_characters()


    quotes = _get(f"/movie/{movie_id}/quote")
    result = {
        "movie": None,
        "characters": {}
    }

    for quote in quotes:
            result["movie"] = movies_cache.get(quote["movie"])
            character_name = character_cache.get(quote["character"])
            dialog = quote["dialog"]

            if character_name not in result["characters"]:
                result["characters"][character_name] = []
            
            result["characters"][character_name].append(dialog)
    
    return result


#Characters

def get_characters(page=1, limit=50, name=None):

    params = {
        "page": page,
        "limit": limit
    }

    if name:
        params["name"] = name

    characters = _get("/character", params=params)

    for character in characters:
        character_cache[character["_id"]] = character["name"]

    return characters


def get_character_by_id(character_id):
    characters = _get(f"/character/{character_id}")

    return characters[0] if characters else None

def get_character_quotes(character_id):
        
    if not movies_cache:
        get_movies()
    if not character_cache:
        get_characters()

    result = {
        "character":None,
        "movies": {}
        }

    quotes = _get(f"/character/{character_id}/quote")

    for quote in quotes:
        result["character"] = character_cache.get(quote["character"])
        movie_name = movies_cache.get(quote["movie"])
        dialog = quote["dialog"]

        if movie_name not in result["movies"]:
            result["movies"][movie_name] = []
        
        result["movies"][movie_name].append(dialog)

    return result


#Quotes

def get_quotes():
    quotes = _get("/quote")
            
    if not movies_cache:
        get_movies()
    if not character_cache:
        get_characters()

    result = {
        "movies":{},
    }

    for quote in quotes:
        movie_name = movies_cache.get(quote["movie"])
        character_name = character_cache.get(quote["character"])
        dialog = quote.get("dialog")
        if not movie_name or not character_name or not dialog:
            continue
        if movie_name not in result["movies"]:
            result["movies"][movie_name] = {}
        if character_name not in result["movies"][movie_name]:
            result["movies"][movie_name][character_name] = []
            
        result["movies"][movie_name][character_name].append({"_id": quote["_id"], "dialog": dialog})

    return result

def get_quotes_by_id(quote_id):
    if not movies_cache:
        get_movies()
    if not character_cache:
        get_characters()


    result = {"movie":None,
              "character":None,
              "dialog":None}
    
    quotes = _get(f"/quote/{quote_id}")

    for quote in quotes:
        result["movie"] = movies_cache.get(quote["movie"])
        result["character"] = character_cache.get(quote["character"])
        result["dialog"] = quote["dialog"]

    return result

def random_quotes():

    if not movies_cache:
        get_movies()
    if not character_cache:
        get_characters()

    endpoint = "/quotes/random"

    headers = {
        "Authorization" : f"Bearer {current_app.config['API_KEY']}"
    }

    result = {"movie":None,
              "character":None,
              "dialog":None}
    
    response = requests.get(BASE_URL + endpoint, headers=headers)
    quote = response.json()

    result["movie"] = movies_cache.get(quote["movie"])
    result["character"] = character_cache.get(quote["character"])
    result["dialog"] = quote["dialog"]
    
    return result
