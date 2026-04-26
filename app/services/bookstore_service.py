from app.models.bookstore import Bookstore
from app.services.book_service import BookService


class BookstoreService:
    def __init__(self):
        self._book_service = BookService()

    def get_info(self):
        return Bookstore

    def get_featured(self, limit: int = 4) -> list:
        return self._book_service.get_top_rated(limit)
