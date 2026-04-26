from dataclasses import dataclass, field


@dataclass
class Book:
    id: str
    title: str
    author: str
    category: str
    price: float
    available_copies: int
    description: str = ''
    avg_rating: float = 0.0
    rating_count: int = 0

    @staticmethod
    def from_dict(d: dict) -> 'Book':
        return Book(
            id=d['id'],
            title=d['title'],
            author=d['author'],
            category=d['category'],
            price=float(d['price']),
            available_copies=int(d['available_copies']),
            description=d.get('description', ''),
            avg_rating=float(d.get('avg_rating', 0.0)),
            rating_count=int(d.get('rating_count', 0)),
        )

    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'title': self.title,
            'author': self.author,
            'category': self.category,
            'price': self.price,
            'available_copies': self.available_copies,
            'description': self.description,
            'avg_rating': self.avg_rating,
            'rating_count': self.rating_count,
        }
