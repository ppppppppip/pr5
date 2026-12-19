import unittest
from routeflow.app import Application


class RF01ServiceInCacheKey(unittest.TestCase):
    """RF-01: одинаковые зона и вес, но разный вид доставки."""

    def setUp(self):
        self.app = Application()

    def test_standard_then_express(self):
        self.assertEqual(self.app.quotes.quote("north", 5, "standard"), 500)
        self.assertEqual(self.app.quotes.quote("north", 5, "express"), 1000)

    def test_express_then_standard(self):
        self.assertEqual(self.app.quotes.quote("north", 5, "express"), 1000)
        self.assertEqual(self.app.quotes.quote("north", 5, "standard"), 500)

    def test_two_bookings_different_service(self):
        a = self.app.bookings.confirm("south", 4, "standard")
        b = self.app.bookings.confirm("south", 4, "express")
        self.assertEqual((a["amount"], b["amount"]), (320, 640))

class RF02TariffUpdate(unittest.TestCase):
    def test_new_rate_after_update(self):
        app = Application()
        self.assertEqual(app.quotes.quote("north", 2, "standard"), 200)
        app.tariffs.update("north", 150)
        self.assertEqual(app.quotes.quote("north", 2, "standard"), 300)