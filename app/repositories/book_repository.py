import json
import os
from app.models.book import Book

_DATA = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'books.json')


class BookRepository:
    def _load(self) -> list:
        with open(_DATA, encoding='utf-8') as f:
            return json.load(f)

    def _save(self, data: list) -> None:
        with open(_DATA, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_all(self) -> list[Book]:
        return [Book.from_dict(b) for b in self._load()]

    def get_by_id(self, book_id: str) -> Book | None:
        for b in self._load():
            if b['id'] == book_id:
                return Book.from_dict(b)
        return None

    def save(self, book: Book) -> None:
        data = self._load()
        for i, b in enumerate(data):
            if b['id'] == book.id:
                data[i] = book.to_dict()
                break
        self._save(data)
