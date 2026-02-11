from flask import Blueprint, render_template
from services.api_service import get_books, get_book_by_id

books_bp = Blueprint("books", __name__)

@books_bp.route('/books')
def books():
    books = get_books()
    return render_template("books.html", books=books)

@books_bp.route('/books/<book_id>')
def book_detail(book_id):
    chapters = get_book_by_id(book_id)
    return render_template("book_detail.html", books = chapters)