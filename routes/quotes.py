from flask import Blueprint, render_template
from services.api_service import get_quotes, get_quotes_by_id, random_quotes

quotes_bp = Blueprint("quotes", __name__)


@quotes_bp.route('/quotes')
def quotes():
    data = get_quotes()
    return render_template("quotes.html", data=data)


@quotes_bp.route('/quotes/<quote_id>')
def quote_detail(quote_id):
    data = get_quotes_by_id(quote_id)
    return render_template("quote_detail.html", data=data)

@quotes_bp.route('/quotes/random')
def random_quote():
    quote = random_quotes()
    return render_template("random_quote.html", quote=quote)