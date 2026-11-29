from typing import List
class Solution:

    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        min_price = min(price for _, price in items)

        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1

        multiples_count = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                for m in range(f, n + 1, f):
                    multiples_count[f] += freq[m]

        bundles = []
        limit = 2 * min_price
        for factor, price in items:
            if price < limit:
                free_options = multiples_count[factor] - 1
                if free_options > 0:
                    bundles.append((price, free_options))

        bundles.sort()

        total_items = 0
        for price, count in bundles:
            if budget < price:
                break
            take = min(count, budget // price)
            total_items += 2 * take
            budget -= take * price

        total_items += budget // min_price

        return total_items