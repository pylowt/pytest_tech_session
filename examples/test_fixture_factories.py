import pytest
from collections.abc import Generator, Callable

from cart import ShoppingCart

@pytest.fixture
def make_cart() -> Generator[Callable[[list[str]], ShoppingCart]]:
    def factory(products: list[str]):
        cart = ShoppingCart({"coffee": 3, "tea": 2})
        for product in products:
            cart.add(product)
        return cart
    yield factory

def test_carts_are_independent(make_cart: Callable[[list[str]], ShoppingCart]):
    cart = make_cart(["coffee"])
    tea_cart = make_cart(["tea"])
    laden_cart = make_cart(["coffee", "tea"])
    # bad_cart = make_cart([1, 2, 3])

    cart.add("coffee")


    assert cart.total_value() == 6
    assert cart.total_items_in_cart() == 2
    assert cart is not tea_cart