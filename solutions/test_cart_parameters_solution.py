import pytest

from cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart({"coffee": 350, "tea": 200})


@pytest.mark.parametrize(
    "products, expected_total",
    [
        pytest.param(["coffee"], 350, id="coffee"),
        pytest.param(["tea"], 200, id="tea"),
        pytest.param(["coffee", "tea"], 550, id="mixed"),
        pytest.param([], 0, id="empty"),
        pytest.param(["coffee", "coffee"], 700, id="repeated-product"),
    ],
)
def test_cart_total(cart, products, expected_total):
    for product in products:
        cart.add(product)

    assert cart.total() == expected_total
