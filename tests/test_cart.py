from cart import ShoppingCart


class TestShoppingCart:
    def test_new_cart_is_empty(self):
        prices = {"coffee": 350, "tea": 200}
        cart = ShoppingCart(prices)

        assert cart.items == []
        assert cart.total() == 0


    def test_adding_a_product(self):
        prices = {"coffee": 350, "tea": 200}
        cart = ShoppingCart(prices)

        cart.add("coffee")

        assert cart.items == ["coffee"]
        assert cart.total() == 350


    def test_adding_multiple_products(self):
        prices = {"coffee": 350, "tea": 200}
        cart = ShoppingCart(prices)

        cart.add("coffee")
        cart.add("tea")
        cart.add("coffee")

        assert cart.total() == 900


    def test_cart_uses_the_supplied_prices(self):
        prices = {"coffee": 350, "tea": 200}
        cart = ShoppingCart(prices)

        prices["coffee"] = 400
        cart.add("coffee")

        assert cart.total() == 400
