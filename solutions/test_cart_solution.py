import pytest

from cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart({"coffee": 350, "tea": 200})


def test_empty_cart(cart):
    assert cart.total() == 0


def test_add_coffee(cart):
    cart.add("coffee")
    assert cart.total() == 350


def test_add_mixed_products(cart):
    cart.add("coffee")
    cart.add("tea")
    assert cart.total() == 550


def test_cart_uses_the_supplied_prices():
    prices = {"coffee": 350, "tea": 200}
    cart = ShoppingCart(prices)

    cart.add("coffee")
    prices["coffee"] = 400
    assert cart.total() == 400
