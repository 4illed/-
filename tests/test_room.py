import unittest
from room import Room


class TestRoom(unittest.TestCase):
    def setUp(self):
        self.room = Room(room_number=101, room_type="Standard", price_per_night=100.0)

    def test_is_available_returns_true_for_available_room(self):
        # Проверка, что метод возвращает True для доступного номера.
        self.assertTrue(self.room.is_available("10-10-2023", "12-10-2023"))

    def test_is_available_returns_false_for_unavailable_room(self):
        # Проверка, что метод возвращает False для недоступного номера.
        # Сначала резервируем номер, делая его недоступным.
        self.room.reserve("10-10-2023", "12-10-2023")
        self.assertFalse(self.room.is_available("10-10-2023", "12-10-2023"))

    def test_reserve_changes_availability(self):
        # Проверка, что после резервирования доступность номера меняется на False.
        self.room.reserve("10-10-2023", "12-10-2023")
        self.assertFalse(self.room.is_available("10-10-2023", "12-10-2023"))


if __name__ == "__main__":
    unittest.main()
