from flask import Blueprint, request, redirect, url_for, abort
from app.services.rating_service import RatingService

bp = Blueprint('ratings', __name__, url_prefix='/ratings')
_service = RatingService()


@bp.route('/', methods=['POST'])
def rate():
    book_id = request.form.get('book_id', '').strip()
    try:
        stars = int(request.form.get('stars', 0))
    except (ValueError, TypeError):
        abort(400)
    if not book_id or not 1 <= stars <= 5:
        abort(400)
    try:
        _service.rate(book_id, stars)
    except ValueError:
        abort(404)
    return redirect(url_for('books.detail', book_id=book_id))
