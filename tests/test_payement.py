import unittest
from booking import Payment


# Dummy booking class with the required 'bookings' attribute.
class DummyBooking:
    def __init__(self):
        self.bookings = []


class TestPayment(unittest.TestCase):
    def setUp(self):
        # Передаем экземпляр DummyBooking вместо None, чтобы Payment
        # мог обратиться к атрибуту bookings.
        self.payment = Payment(booking=DummyBooking())

    def test_process_payment_successful(self):
        # Проверка успешной оплаты при достаточной сумме.
        # Предполагаем, что когда сумма оплаты 100, а доступных
        # средств 150, оплата проходит успешно.
        result = self.payment.process_payment(100, 150)
        self.assertTrue(result)

    def test_process_payment_insufficient(self):
        # Проверка отказа в оплате при недостаточной сумме.
        # Предполагаем, что когда сумма оплаты 200, а доступны
        # средства 150, оплата не проходит.
        result = self.payment.process_payment(200, 150)
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
