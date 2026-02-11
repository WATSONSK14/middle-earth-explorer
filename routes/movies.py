from flask import Blueprint, render_template
from services.api_service import get_movies, get_movie_by_id, get_movies_quote

movies_bp = Blueprint("movies", __name__)

@movies_bp.route('/movies')
def movies():
    movies = get_movies()
    return render_template("movies.html", movies=movies)

@movies_bp.route('/movies/<movie_id>')
def movie_detail(movie_id):
    movie = get_movie_by_id(movie_id)

    if not movie:
        return "Movie not found", 404
    
    return render_template("movie_detail.html", movie=movie)

@movies_bp.route("/movies/<movie_id>/quote")
def movie_quotes(movie_id):
    data = get_movies_quote(movie_id)
    return render_template("movies_quote.html", data=data)