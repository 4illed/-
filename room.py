from datetime import datetime


class Room:
    """
    Класс Room представляет отдельный номер отеля.

    Атрибуты:
        room_number: Номер комнаты.
        room_type: Тип комнаты (например, Single, Double, Suite).
        price_per_night: Цена за ночь.
        available: Флаг, указывающий, доступна ли комната.
        bookings: Список бронирований для данного номера. Каждое бронирование – словарь с ключами\
        "check_in_date" и "check_out_date", даты представлены в формате 'd-m-y'.
    """

    def __init__(self, room_number, room_type, price_per_night, available=True):
        """
        Инициализирует объект Room.

        Параметры:
            room_number: Номер комнаты.
            room_type: Тип комнаты.
            price_per_night: Цена за ночь.
            available (bool): Статус доступности номера (по умолчанию True).
        """
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.available = available
        self.bookings = []

    def is_available(self, check_in_date, check_out_date):
        """
        Проверяет доступность номера на заданные даты.

        Параметры:
            check_in_date (str): Дата заезда в формате 'd-m-y'.
            check_out_date (str): Дата выезда в формате 'd-m-y'.

        Возвращает:
            bool: True, если номер доступен для бронирования на указанные даты, иначе False.
        """
        if not self.available:
            return False

        # Преобразуем входные даты в объекты datetime для сравнения.
        check_in = datetime.strptime(check_in_date, "%d-%m-%Y")
        check_out = datetime.strptime(check_out_date, "%d-%m-%Y")

        # Проверяем, пересекаются ли заданные даты с уже существующими бронированиями.
        for booking in self.bookings:
            b_check_in = datetime.strptime(booking["check_in_date"], "%d-%m-%Y")
            b_check_out = datetime.strptime(booking["check_out_date"], "%d-%m-%Y")
            # Если даты пересекаются, номер считается недоступным.
            if not (check_out <= b_check_in or check_in >= b_check_out):
                return False

        return True

    def reserve(self):
        """
        Резервирует номер, изменяя статус доступности на False.
        """
        self.available = False

    def cancel_reservation(self):
        """
        Отменяет резервирование номера, устанавливая статус доступности на True.
        """
        self.available = True

    def __str__(self):
        """
        Возвращает строковое представление номера.

        Возвращает:
            str: Информация о номере, например 'Room 101 (Single) - $100/night - Available'.
        """
        status = "Available" if self.available else "Reserved"
        return (
            f"Room {self.room_number} ({self.room_type}) - "
            f"${self.price_per_night}/night - {status}"
        )
