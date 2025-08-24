import unittest
from hotel import Hotel


# Создаем фиктивный класс для тестирования, имитирующий поведение Room.
class FakeRoom:
    def __init__(self, room_number, available=True):
        self.room_number = room_number
        self.available = available

    def is_available(self, check_in_date, check_out_date):
        return self.available

    def __str__(self):
        return f"Room {self.room_number}"


class TestHotel(unittest.TestCase):
    def setUp(self):
        self.hotel = Hotel("Test Hotel")

    def test_add_room(self):
        # Проверка, что номер добавляется в список номеров и данные корректны
        room = FakeRoom(room_number=101, available=True)
        self.hotel.add_room(room)
        self.assertEqual(len(self.hotel.rooms), 1)
        added_room = self.hotel.rooms[0]
        self.assertEqual(added_room.room_number, 101)
        self.assertTrue(added_room.is_available("2023-10-10", "2023-10-12"))

    def test_find_available_rooms_when_available(self):
        # Проверка поиска доступных номеров, когда есть доступный номер
        available_room = FakeRoom(room_number=102, available=True)
        unavailable_room = FakeRoom(room_number=103, available=False)
        self.hotel.add_room(available_room)
        self.hotel.add_room(unavailable_room)
        available_rooms = self.hotel.find_available_rooms("2023-10-10", "2023-10-12")
        self.assertEqual(len(available_rooms), 1)
        self.assertEqual(available_rooms[0].room_number, 102)

    def test_find_available_rooms_when_none_available(self):
        # Проверка ситуации, когда доступных номеров нет
        room1 = FakeRoom(room_number=201, available=False)
        room2 = FakeRoom(room_number=202, available=False)
        self.hotel.add_room(room1)
        self.hotel.add_room(room2)
        available_rooms = self.hotel.find_available_rooms("2023-10-15", "2023-10-17")
        self.assertEqual(available_rooms, [])

    def test_get_room_by_number_found(self):
        # Проверка, что метод возвращает правильный номер по его идентификатору
        room = FakeRoom(room_number=301, available=True)
        self.hotel.add_room(room)
        found_room = self.hotel.get_room_by_number(301)
        self.assertIsNotNone(found_room)
        self.assertEqual(found_room.room_number, 301)

    def test_get_room_by_number_not_found(self):
        # Проверка ситуации, когда номер не найден
        room = FakeRoom(room_number=401, available=True)
        self.hotel.add_room(room)
        not_found_room = self.hotel.get_room_by_number(999)
        self.assertIsNone(not_found_room)

    def test_str_representation(self):
        # Дополнительный тест для метода __str__
        room1 = FakeRoom(room_number=501, available=True)
        room2 = FakeRoom(room_number=502, available=True)
        self.hotel.add_room(room1)
        self.hotel.add_room(room2)
        expected_str = "Hotel Test Hotel with 2 rooms"
        self.assertEqual(str(self.hotel), expected_str)


if __name__ == "__main__":
    unittest.main()
