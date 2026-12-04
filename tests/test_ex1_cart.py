from examples.cart import ShoppingCart

# Exercise 1: Create one fixture to simplify the cart instantiation across the tests

def test_empty_cart():
    prices = {"coffee": 350, "tea": 200}
    cart = ShoppingCart(prices)

    assert cart.total_value() == 0


def test_add_coffee():
    prices = {"coffee": 350, "tea": 200}
    cart = ShoppingCart(prices)

    cart.add("coffee")

    assert cart.total_value() == 350


def test_add_mixed_products():
    prices = {"coffee": 350, "tea": 200}
    cart = ShoppingCart(prices)

    cart.add("coffee")
    cart.add("tea")

    assert cart.total_value() == 550


def test_cart_uses_the_supplied_prices():
    prices = {"coffee": 350, "tea": 200}
    cart = ShoppingCart(prices)

    cart.add("coffee")
    prices["coffee"] = 400

    assert cart.total_value() == 400
