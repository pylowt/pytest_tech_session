import unittest

from examples.cart import ShoppingCart

# Exercise 3: migrate TestCase setup, assertions, subtests and exceptions.

class TestShoppingCart(unittest.TestCase):
    def setUp(self):
        self.prices = {"coffee": 350, "tea": 200}
        self.cart = ShoppingCart(self.prices)

    def test_starts_empty(self):
        self.assertEqual(self.cart.total_value(), 0)
        self.assertEqual(self.cart.items, [])

    def test_add_product(self):
        self.cart.add("coffee")

        self.assertIn("coffee", self.cart.items)
        self.assertEqual(self.cart.total_value(), 350)

    def test_unknown_product(self):
        with self.assertRaises(KeyError) as error:
            self.cart.add("cake")

        self.assertEqual(error.exception.args, ("cake",))
        self.assertEqual(self.cart.items, [])

    def test_totals(self):
        cases = [
            ([], 0),
            (["coffee"], 350),
            (["tea"], 200),
            (["coffee", "tea"], 550),
            (["coffee", "coffee"], 700),
        ]
        for products, expected in cases:
            with self.subTest(products=products):
                cart = ShoppingCart(self.prices)
                for product in products:
                    cart.add(product)
                self.assertEqual(cart.total_value(), expected)
