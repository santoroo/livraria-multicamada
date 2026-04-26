import json
import os
from app.models.rating import Rating

_DATA = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'ratings.json')


class RatingRepository:
    def _load(self) -> list:
        if not os.path.exists(_DATA):
            return []
        with open(_DATA, encoding='utf-8') as f:
            return json.load(f)

    def _save(self, data: list) -> None:
        with open(_DATA, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_by_book(self, book_id: str) -> list[Rating]:
        return [Rating.from_dict(r) for r in self._load() if r['book_id'] == book_id]

    def save(self, rating: Rating) -> None:
        data = self._load()
        data.append(rating.to_dict())
        self._save(data)
