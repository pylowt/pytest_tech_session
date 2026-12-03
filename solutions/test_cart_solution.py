import pytest

from cart import ShoppingCart

class TestShoppingCart:
    @pytest.fixture
    def prices(self):
        return {"coffee": 350, "tea": 200}


    @pytest.fixture
    def cart(self, prices):
        return ShoppingCart(prices)


    def test_new_cart_is_empty(self, cart):
        assert cart.items == []
        assert cart.total() == 0


    def test_adding_a_product(self, cart):
        cart.add("coffee")

        assert cart.items == ["coffee"]
        assert cart.total() == 350


    def test_adding_multiple_products(self, cart):
        cart.add("coffee")
        cart.add("tea")
        cart.add("coffee")

        assert cart.total() == 900


    def test_cart_uses_the_supplied_prices(self, cart, prices):
        assert cart.prices is prices

        prices["coffee"] = 400
        cart.add("coffee")

        assert cart.total() == 400
