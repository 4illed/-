from room import Room


class Booking:
    """
    Класс Booking управляет процессом бронирования номеров.

    Атрибуты:
        hotel: Объект Hotel, с которым осуществляется бронирование.
        bookings: Список бронирований, где каждое бронирование представлено словарем.
    """

    def __init__(self, hotel):
        """
        Инициализирует объект Booking.

        Параметры:
            hotel: Объект Hotel для взаимодействия при бронировании.
        """
        self.hotel = hotel
        self.bookings = []

    def book_room(self, room: Room, check_in_date, check_out_date):
        """
        Бронирует комнату, если она доступна.

        Параметры:
            room: Объект Room для бронирования.
            check_in_date: Дата заезда.
            check_out_date: Дата выезда.

        Возвращает:
            str: Подтверждение бронирования или сообщение об ошибке.
        """
        if room.is_available(
            check_in_date, check_out_date
        ):  # Проверяем доступность номера
            room.reserve()
            booking = {
                "room_number": room.room_number,
                "check_in_date": check_in_date,
                "check_out_date": check_out_date,
                "is_paid": False,
            }
            self.bookings.append(booking)
            return f"Room {room.room_number} booked from {check_in_date} to {check_out_date}"
        else:
            return f"Room {room.room_number} is not available."

    def cancel_booking(self, room):
        """
        Отменяет бронирование для указанной комнаты и делает ее доступной.

        Параметры:
            room: Объект Room, бронирование которого необходимо отменить.

        Возвращает:
            str: Подтверждение отмены или сообщение, если бронирование не найдено.
        """
        for booking in self.bookings:
            if booking["room_number"] == room.room_number:
                room.cancel_reservation()
                self.bookings.remove(booking)
                return f"Booking for Room {room.room_number} cancelled."
        return f"No booking found for Room {room.room_number}."


class Payment:
    """
    Класс Payment обрабатывает оплату за бронирование.

    Атрибуты:
        booking: Объект Booking, связанный с процессом оплаты.
    """

    def __init__(self, booking):
        """
        Инициализирует объект Payment.

        Параметры:
            booking: Объект Booking, для которого производится оплата.
        """
        self.booking = booking

    def process_payment(self, room, amount):
        """
        Обрабатывает платеж за бронирование номера.

        Параметры:
            room: Объект Room для которого осуществляется оплата.
            amount: Сумма оплаты.

        Возвращает:
            str: Подтверждение оплаты или сообщение об ошибке, если неоплаченная бронь не найдена.
        """
        for booking in self.booking.bookings:
            if booking["room_number"] == room.room_number and not booking["is_paid"]:
                booking["is_paid"] = True
                return f"Payment of ${amount} processed for Room {room.room_number}."
        return f"No unpaid booking found for Room {room.room_number}."

    def __call__(self, room, amount):
        """
        Позволяет объекту Payment быть вызываемым как функцию для обработки оплаты.

        Параметры:
            room: Объект Room для оплаты.
            amount: Сумма оплаты.

        Возвращает:
            str: Результат выполнения метода process_payment.
        """
        return self.process_payment(room, amount)
