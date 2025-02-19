from room import Room  # импорт класса Room из модуля room


class Hotel:
    """
    Класс Hotel представляет отель с набором номеров.
    """

    def __init__(self, name):
        """
        Инициализирует объект отеля.

        Параметры:
            name (str): Имя отеля.
        """
        self.name = name  # имя отеля
        self.rooms = []  # список номеров в отеле

    def add_room(self, room: Room):
        """
        Добавляет новый номер в отель.

        Параметры:
            room (Room): Объект номера для добавления.
        """
        self.rooms.append(room)  # добавляем номер в список

    def find_available_rooms(self, check_in_date, check_out_date):
        """
        Находит доступные номера на заданные даты.

        Параметры:
            check_in_date: Дата заезда.
            check_out_date: Дата выезда.

        Возвращает:
            list: Список объектов Room, которые доступны для бронирования.
        """
        return [
            room
            for room in self.rooms
            if room.is_available(check_in_date, check_out_date)
        ]

    def get_room_by_number(self, room_number):
        """
        Получает информацию о номере по его номеру.

        Параметры:
            room_number: Номер комнаты для поиска.

        Возвращает:
            Room или None: Объект Room, если такой номер найден, иначе None.
        """
        for room in self.rooms:
            if room.room_number == room_number:
                return room
        return None

    def __str__(self):
        """
        Возвращает строковое представление отеля.

        Возвращает:
            str: Строка с информацией об отеле, например 'Hotel Grand Palace with 10 rooms'.
        """
        return f"Hotel {self.name} with {len(self.rooms)} rooms"
