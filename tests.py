import unittest
import datetime
import surfshop


class ShoppingCartTests(unittest.TestCase):

    def setUp(self):
        self.cart = surfshop.ShoppingCart()

    def test_add_one_surfboard(self):
        result = self.cart.add_surfboards(1)
        self.assertEqual(result, "Successfully added 1 surfboard to cart!")

    def test_add_two_surfboards(self):
        result = self.cart.add_surfboards(2)
        self.assertEqual(result, "Successfully added 2 surfboards to cart!")

    @unittest.skip("Off season: limit of 4 surfboards not enforced right now.")
    def test_add_too_many_surfboards_raises_error(self):
        with self.assertRaises(surfshop.TooManyBoardsError):
            self.cart.add_surfboards(5)

    def test_apply_locals_discount_sets_true(self):
        self.cart.apply_locals_discount()
        self.assertTrue(self.cart.locals_discount)

    def test_add_surfboards_parameterized(self):
        for qty in (2, 3, 4):
            with self.subTest(qty=qty):
                cart = surfshop.ShoppingCart()
                result = cart.add_surfboards(qty)
                expected = f"Successfully added {qty} surfboard{'s' if qty != 1 else ''} to cart!"
                self.assertEqual(result, expected)

    def test_set_checkout_date_raises_for_past_date(self):
        past_date = datetime.datetime.now() - datetime.timedelta(days=1)
        with self.assertRaises(surfshop.CheckoutDateError):
            self.cart.set_checkout_date(past_date)


if __name__ == "__main__":
    unittest.main()