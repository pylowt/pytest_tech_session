from cart import ShoppingCart

# Create fixture and use parametrization to only have one test

def test_coffee_total():
    cart = ShoppingCart({"coffee": 350, "tea": 200})
    cart.add("coffee")
    assert cart.total() == 350


def test_tea_total():
    cart = ShoppingCart({"coffee": 350, "tea": 200})
    cart.add("tea")
    assert cart.total() == 200


def test_mixed_total():
    cart = ShoppingCart({"coffee": 350, "tea": 200})
    cart.add("coffee")
    cart.add("tea")
    assert cart.total() == 550
