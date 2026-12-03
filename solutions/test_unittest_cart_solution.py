import pytest

from cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart({"coffee": 350, "tea": 200})


def test_starts_empty(cart):
    assert cart.total() == 0
    assert cart.items == []


def test_add_product(cart):
    cart.add("coffee")
    assert "coffee" in cart.items
    assert cart.total() == 350


def test_unknown_product(cart):
    with pytest.raises(KeyError) as error:
        cart.add("cake")

    assert error.value.args == ("cake",)
    assert cart.items == []


@pytest.mark.parametrize(
    "products,expected",
    [
        pytest.param([], 0, id="empty"),
        pytest.param(["coffee"], 350, id="coffee"),
        pytest.param(["tea"], 200, id="tea"),
        pytest.param(["coffee", "tea"], 550, id="mixed"),
        pytest.param(["coffee", "coffee"], 700, id="repeated-product"),
    ],
)
def test_totals(cart, products, expected):
    for product in products:
        cart.add(product)
    assert cart.total() == expected
