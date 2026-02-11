from flask import Blueprint, render_template, request
from services.api_service import get_characters, get_character_by_id, get_character_quotes

characters_bp = Blueprint("characters", __name__)



@characters_bp.route("/characters")
def characters():

    page = request.args.get("page", 1, type=int)
    name = request.args.get("name", "", type=str)

    characters = get_characters(page=page, limit=50, name=name)

    total_pages = 19

    return render_template(
        "characters.html",
        characters=characters,
        page=page,
        total_pages=total_pages,
        name=name
    )



@characters_bp.route("/characters/<character_id>")
def character_detail(character_id):
    character = get_character_by_id(character_id)
    return render_template("character_detail.html", character=character)

@characters_bp.route("/characters/<character_id>/quote")
def character_quotes(character_id):

    data = get_character_quotes(character_id)
    return render_template("character_quotes.html", data=data)