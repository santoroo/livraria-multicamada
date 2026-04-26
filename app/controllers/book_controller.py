from flask import Blueprint, render_template, request, abort
from app.services.book_service import BookService

bp = Blueprint('books', __name__, url_prefix='/books')
_service = BookService()


@bp.route('/')
def list_books():
    category = request.args.get('category', '')
    books = _service.search(category, 'category') if category else _service.get_all()
    categories = ['ficção', 'técnico', 'infantil']
    return render_template('books/list.html', books=books, categories=categories, selected_category=category)


@bp.route('/search')
def search():
    query = request.args.get('q', '').strip()
    filter_by = request.args.get('by', 'all')
    books = _service.search(query, filter_by) if query else _service.get_all()
    categories = ['ficção', 'técnico', 'infantil']
    return render_template('books/list.html', books=books, categories=categories,
                           query=query, filter_by=filter_by, selected_category='')


@bp.route('/<book_id>')
def detail(book_id):
    book = _service.get_by_id(book_id)
    if not book:
        abort(404)
    suggestions = _service.get_suggestions(book_id, book.category)
    return render_template('books/detail.html', book=book, suggestions=suggestions)
