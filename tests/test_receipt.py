from cart import ShoppingCart


def test_writing_a_receipt(tmp_path):
    cart = ShoppingCart({"coffee": 350, "tea": 200})
    cart.add("coffee")
    receipt = (tmp_path / "receipt.txt").open("w+", encoding="utf-8")
    try:
        receipt.write(f"Total: {cart.total()} pence\n")
        receipt.seek(0)

        assert receipt.read() == "Total: 350 pence\n"
        assert not receipt.closed
    finally:
        receipt.close()
