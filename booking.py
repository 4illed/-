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
        self.booked_rooms = []

    def book_room(self, room, check_in_date, check_out_date):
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
            room.reserve(check_in_date, check_out_date)
            self.booked_rooms.append(room)
            return True
        return False

    def cancel_booking(self, room, check_in_date, check_out_date):
        """
        Отменяет бронирование для указанной комнаты и делает ее доступной.

        Параметры:
            room: Объект Room, бронирование которого необходимо отменить.

        Возвращает:
            str: Подтверждение отмены или сообщение, если бронирование не найдено.
        """
        if room in self.booked_rooms:
            room.cancel_reservation(check_in_date, check_out_date)
            self.booked_rooms.remove(room)
            return True
        return False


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

    def process_payment(self, amount, funds):
        """
        Обрабатывает платеж.

        Параметры:
            amount (int or float): Требуемая сумма платежа.
            funds (int or float): Доступные средства.

        Возвращает:
            bool: True, если средства достаточны (то есть funds >= amount), иначе False.
        """
        if funds >= amount:
            # Вместо добавления числа, добавляем словарь с данными о платеже,
            # чтобы избежать обращения к несуществующему атрибуту room_number.
            self.booking.bookings.append({"amount": amount})
            return True
        else:
            return False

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
