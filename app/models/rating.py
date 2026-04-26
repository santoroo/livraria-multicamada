from dataclasses import dataclass


@dataclass
class Rating:
    id: str
    book_id: str
    stars: int  # 1–5
    rated_at: str

    @staticmethod
    def from_dict(d: dict) -> 'Rating':
        return Rating(
            id=d['id'],
            book_id=d['book_id'],
            stars=int(d['stars']),
            rated_at=d['rated_at'],
        )

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'book_id': self.book_id,
            'stars': self.stars,
            'rated_at': self.rated_at,
        }
