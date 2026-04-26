import json
import os
from app.models.reservation import Reservation

_DATA = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'reservations.json')


class ReservationRepository:
    def _load(self) -> list:
        if not os.path.exists(_DATA):
            return []
        with open(_DATA, encoding='utf-8') as f:
            return json.load(f)

    def _save(self, data: list) -> None:
        with open(_DATA, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def get_by_id(self, res_id: str) -> Reservation | None:
        for r in self._load():
            if r['id'] == res_id:
                return Reservation.from_dict(r)
        return None

    def save(self, reservation: Reservation) -> None:
        data = self._load()
        for i, r in enumerate(data):
            if r['id'] == reservation.id:
                data[i] = reservation.to_dict()
                self._save(data)
                return
        data.append(reservation.to_dict())
        self._save(data)
