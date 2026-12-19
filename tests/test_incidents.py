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

class RF03FixedAmount(unittest.TestCase):
    """Сумма подтверждённой заявки не меняется при смене тарифа."""

    def test_receipt_keeps_confirmed_amount(self):
        app = Application()
        order = app.bookings.confirm("north", 2, "standard")
        app.tariffs.update("north", 150)
        self.assertEqual(app.receipts.receipt(order["number"])["amount"], 200)

    def test_new_booking_uses_new_rate_old_stays(self):
        app = Application()
        old = app.bookings.confirm("north", 2, "standard")
        app.tariffs.update("north", 150)
        new = app.bookings.confirm("north", 2, "standard")
        self.assertEqual(new["amount"], 300)
        self.assertEqual(app.receipts.receipt(old["number"])["amount"], 200)

class RF04Validation(unittest.TestCase):
    """Граничные и негативные случаи из README."""

    def setUp(self):
        self.app = Application()

    def test_weight_must_be_positive_integer(self):
        for bad in (0, -1, 2.5, "3", True):
            with self.subTest(weight=bad):
                with self.assertRaises(ValueError):
                    self.app.bookings.confirm("north", bad, "standard")

    def test_unknown_service_rejected(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("north", 1, "drone")

    def test_unknown_zone_rejected_as_value_error(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("east", 1, "standard")

    def test_rejected_booking_is_not_stored(self):
        with self.assertRaises(ValueError):
            self.app.bookings.confirm("east", 1, "standard")
        ok = self.app.bookings.confirm("north", 1, "standard")
        self.assertEqual(ok["number"], 1)

    def test_amount_is_integer(self):
        order = self.app.bookings.confirm("south", 7, "express")
        self.assertEqual(order["amount"], 1120)
        self.assertIsInstance(order["amount"], int)

    def test_lanes(self):
        std = self.app.bookings.confirm("north", 1, "standard")
        exp = self.app.bookings.confirm("north", 1, "express")
        lane = self.app.dispatch.lane
        self.assertEqual(lane(self.app.store.get(std["number"])), "regular")
        self.assertEqual(lane(self.app.store.get(exp["number"])), "priority")