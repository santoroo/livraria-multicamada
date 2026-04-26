from flask import Blueprint, render_template, request, redirect, url_for, abort
from app.services.reservation_service import ReservationService
from app.services.book_service import BookService

bp = Blueprint('reservations', __name__, url_prefix='/reservations')
_reservation_service = ReservationService()
_book_service = BookService()


@bp.route('/new/<book_id>')
def new(book_id):
    book = _book_service.get_by_id(book_id)
    if not book or book.available_copies == 0:
        abort(404)
    return render_template('reservations/new.html', book=book)


@bp.route('/', methods=['POST'])
def create():
    book_id = request.form.get('book_id', '').strip()
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    if not book_id or not name or not email:
        abort(400)
    try:
        reservation = _reservation_service.create(book_id, name, email)
    except ValueError:
        abort(409)
    return redirect(url_for('reservations.confirmation', res_id=reservation.id))


@bp.route('/<res_id>')
def confirmation(res_id):
    reservation = _reservation_service.get_by_id(res_id)
    if not reservation:
        abort(404)
    return render_template('reservations/confirmation.html', reservation=reservation)


@bp.route('/<res_id>/cancel', methods=['POST'])
def cancel(res_id):
    try:
        reservation = _reservation_service.cancel(res_id)
    except ValueError:
        abort(404)
    return render_template('reservations/confirmation.html', reservation=reservation)
