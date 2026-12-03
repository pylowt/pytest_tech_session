import pytest

from cart import ShoppingCart


@pytest.fixture
def receipt(tmp_path):
    stream = (tmp_path / "receipt.txt").open("w+", encoding="utf-8")
    print("SETUP: receipt opened")
    try:
        yield stream
    finally:
        stream.close()
        print(f"TEARDOWN: receipt closed={stream.closed}")


def test_writing_a_receipt(receipt):
    cart = ShoppingCart({"coffee": 350, "tea": 200})
    cart.add("coffee")

    receipt.write(f"Total: {cart.total()} pence\n")
    receipt.seek(0)

    assert receipt.read() == "Total: 350 pence\n"
    assert not receipt.closed
