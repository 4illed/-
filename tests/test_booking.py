import unittest
from booking import Booking
from room import Room
from hotel import Hotel  # Import the Hotel class


class TestBooking(unittest.TestCase):
    def setUp(self):
        self.hotel = Hotel("Test Hotel")
        self.booking = Booking(self.hotel)  # Pass the hotel instance to Booking
        self.room = Room(room_number=101, room_type="Standard", price_per_night=100.0)

    def test_book_room_successful(self):
        # Проверка успешного бронирования доступного номера.
        result = self.booking.book_room(self.room, "10-10-2023", "12-10-2023")
        self.assertTrue(result)
        # Проверка, что номер добавляется в список забронированных.
        self.assertIn(self.room, self.booking.booked_rooms)
        # Проверка, что номер становится недоступным после бронирования.
        self.assertFalse(self.room.is_available("10-10-2023", "12-10-2023"))

    def test_book_room_unavailable(self):
        # Сначала резервируем номер напрямую, имитируя, что он уже недоступен.
        self.room.reserve("10-10-2023", "12-10-2023")
        # Попытка забронировать недоступный номер должна завершиться неудачей.
        result = self.booking.book_room(self.room, "10-10-2023", "12-10-2023")
        self.assertFalse(result)
        # Убедимся, что номер не был вновь добавлен в список забронированных.
        self.assertNotIn(self.room, self.booking.booked_rooms)

    def test_cancel_booking_successful(self):
        # Бронирование номера.
        self.booking.book_room(self.room, "10-10-2023", "12-10-2023")
        # Отмена бронирования.
        result = self.booking.cancel_booking(self.room, "10-10-2023", "12-10-2023")
        self.assertTrue(result)
        # Проверка, что номер удалён из списка забронированных.
        self.assertNotIn(self.room, self.booking.booked_rooms)
        # Проверка, что отменённый номер снова становится доступным.
        self.assertTrue(self.room.is_available("10-10-2023", "12-10-2023"))


if __name__ == "__main__":
    unittest.main()
