from flask import Flask


def create_app() -> Flask:
    app = Flask(__name__, template_folder='templates', static_folder='../static')
    app.secret_key = 'livraria-multicamada-secret'

    from app.controllers.bookstore_controller import bp as bookstore_bp
    from app.controllers.book_controller import bp as books_bp
    from app.controllers.reservation_controller import bp as reservations_bp
    from app.controllers.rating_controller import bp as ratings_bp

    app.register_blueprint(bookstore_bp)
    app.register_blueprint(books_bp)
    app.register_blueprint(reservations_bp)
    app.register_blueprint(ratings_bp)

    return app
