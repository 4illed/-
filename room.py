from datetime import datetime, timedelta


class Room:
    """
    Класс Room представляет отдельный номер отеля.

    Атрибуты:
        room_number: Номер комнаты.
        room_type: Тип комнаты (например, Single, Double, Suite).
        price_per_night: Цена за ночь.
        bookings: Список дат (в формате 'd-m-Y'), когда номер уже забронирован.
    """

    def __init__(self, room_number, room_type, price_per_night):
        """
        Инициализирует объект Room.

        Параметры:
            room_number: Номер комнаты.
            room_type: Тип комнаты.
            price_per_night: Цена за ночь.
        """
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.bookings = []  # Теперь хранит все даты, когда номер занят

    def _get_date_range(self, check_in_date, check_out_date):
        """
        Вспомогательный метод для получения списка дат в заданном диапазоне.

        Параметры:
            check_in_date (str): Дата заезда в формате 'd-m-Y'.
            check_out_date (str): Дата выезда в формате 'd-m-Y'.

        Возвращает:
            list[str]: Список дат в формате 'd-m-Y' начиная с даты заезда
            и до дня перед датой выезда.
        """
        start = datetime.strptime(check_in_date, "%d-%m-%Y")
        end = datetime.strptime(check_out_date, "%d-%m-%Y")
        dates = []
        current = start
        while current < end:
            dates.append(current.strftime("%d-%m-%Y"))
            current += timedelta(days=1)
        return dates

    def is_available(self, check_in_date, check_out_date):
        """
        Проверяет доступность номера на заданные даты.

        Параметры:
            check_in_date (str): Дата заезда в формате 'd-m-Y'.
            check_out_date (str): Дата выезда в формате 'd-m-Y'.

        Возвращает:
            bool: True если ни одна из дат бронирования
            не пересекается с забронированными датами, иначе False.
        """
        desired_dates = self._get_date_range(check_in_date, check_out_date)
        for date in desired_dates:
            if date in self.bookings:
                return False
        return True

    def reserve(self, check_in_date, check_out_date):
        """
        Резервирует номер на указанные даты, добавляя каждую дату в список бронирований.

        Параметры:
            check_in_date (str): Дата заезда в формате 'd-m-Y'.
            check_out_date (str): Дата выезда в формате 'd-m-Y'.
        """
        dates = self._get_date_range(check_in_date, check_out_date)
        self.bookings.extend(dates)

    def cancel_reservation(self, check_in_date, check_out_date):
        """
        Отменяет резервирование номера, удаляя даты из списка бронирований.

        Параметры:
            check_in_date (str): Дата заезда в формате 'd-m-Y'.
            check_out_date (str): Дата выезда в формате 'd-m-Y'.
        """
        dates = self._get_date_range(check_in_date, check_out_date)
        for date in dates:
            if date in self.bookings:
                self.bookings.remove(date)

    def __str__(self):
        """
        Возвращает строковое представление номера.

        Возвращает:
            str: Информация о номере, например
                'Room 101 (Standard) - $100.0/night - Available'
                или 'Room 101 (Standard) - $100.0/
                night - Booked on: 10-10-2023, 11-10-2023'
        """
        if not self.bookings:
            status = "Available"
        else:
            # Сортируем даты бронирования для наглядности.
            booked_dates = sorted(
                set(self.bookings), key=lambda d: datetime.strptime(d, "%d-%m-%Y")
            )
            status = "Booked on: " + ", ".join(booked_dates)
        return (
            f"Room {self.room_number} ({self.room_type}) - "
            f"${self.price_per_night}/night - {status}"
        )
