from examples.cart import ShoppingCart


def test_receipt_contains_total(tmp_path):
    cart = ShoppingCart({"coffee": 350, "tea": 200})
    cart.add("coffee")
    cart.add("tea")
    receipt = (tmp_path / "receipt.txt").open("w+", encoding="utf-8")
    print("SETUP: receipt opened")
    try:
        receipt.write(f"Total: {cart.total_value()}p\n")
        receipt.seek(0)
        assert receipt.read() == "Total: 550p\n"
    finally:
        receipt.close()
        print(f"TEARDOWN: receipt closed = {receipt.closed}")
