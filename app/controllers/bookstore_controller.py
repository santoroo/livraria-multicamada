from flask import Blueprint, render_template
from app.services.bookstore_service import BookstoreService

bp = Blueprint('bookstore', __name__)
_service = BookstoreService()


@bp.route('/')
def index():
    featured = _service.get_featured()
    return render_template('index.html', books=featured)


@bp.route('/info')
def info():
    bookstore = _service.get_info()
    return render_template('bookstore/info.html', bookstore=bookstore)
