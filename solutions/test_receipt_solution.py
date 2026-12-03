import tempfile

import pytest

from cart import ShoppingCart


@pytest.fixture
def receipt():
    handle = tempfile.TemporaryFile(mode="w+", encoding="utf-8")
    try:
        print("SETUP: receipt opened")
        yield handle
    finally:
        handle.close()
        print(f"TEARDOWN: receipt closed = {handle.closed}")


def test_receipt_contains_total(receipt):
    cart = ShoppingCart({"coffee": 350, "tea": 200})
    cart.add("coffee")
    cart.add("tea")

    receipt.write(f"Total: {cart.total()}p\n")
    receipt.seek(0)

    assert receipt.read() == "Total: 550p\n"
