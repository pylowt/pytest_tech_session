class ShoppingCart:
    def __init__(self, prices: dict[str, int]) -> None:
        self.prices = prices # For example purposes!
        self.items: list[str] = []

    def add(self, product: str) -> None:
        if product not in self.prices:
            raise KeyError(product)
        self.items.append(product)

    def total(self) -> int:
        return sum(self.prices[product] for product in self.items)
