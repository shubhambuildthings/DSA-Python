class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.counter = 0

        self.price_map = {}
        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.counter += 1
        total = 0

        for i in range(len(product)):
            total += self.price_map[product[i]] * amount[i]

        if self.counter % self.n == 0:
            total *= (1 - self.discount / 100)
        return total