import uuid
from datetime import datetime
from app.models.rating import Rating
from app.repositories.rating_repository import RatingRepository
from app.services.book_service import BookService


class RatingService:
    def __init__(self):
        self._repo = RatingRepository()
        self._book_service = BookService()

    def rate(self, book_id: str, stars: int) -> Rating:
        if not 1 <= stars <= 5:
            raise ValueError('Avaliação deve ser entre 1 e 5 estrelas')
        book = self._book_service.get_by_id(book_id)
        if not book:
            raise ValueError('Livro não encontrado')
        rating = Rating(
            id=uuid.uuid4().hex[:8],
            book_id=book_id,
            stars=stars,
            rated_at=datetime.now().strftime('%d/%m/%Y %H:%M'),
        )
        self._repo.save(rating)
        all_ratings = self._repo.get_by_book(book_id)
        avg = sum(r.stars for r in all_ratings) / len(all_ratings)
        self._book_service.update_rating(book_id, round(avg, 1), len(all_ratings))
        return rating

    def get_by_book(self, book_id: str) -> list[Rating]:
        return self._repo.get_by_book(book_id)
