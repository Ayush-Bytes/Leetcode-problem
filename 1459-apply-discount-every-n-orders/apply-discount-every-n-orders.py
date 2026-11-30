class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.customer_count = 0
        self.price_map = {prod: price for prod, price in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        subtotal = 0
        for prod_id, qty in zip(product, amount):
            subtotal += self.price_map[prod_id] * qty
        
        if self.customer_count % self.n == 0:
            return subtotal * ((100 - self.discount) / 100)
        
        return float(subtotal)