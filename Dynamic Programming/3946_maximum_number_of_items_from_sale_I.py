# logic understood from chatgpt
from math import inf
from typing import List


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        dp = [0] * (budget + 1)
        cheapest = inf

        for factor, price in items:
            cheapest = min(cheapest, price)

            total_gained = sum(1 for f, _ in items if f % factor == 0)

            for b in range(budget, price - 1, -1):
                dp[b] = max(dp[b], dp[b - price] + total_gained)

        ans = 0
        for spent, items_gained in enumerate(dp):
            leftover_money = budget - spent
            extra_items = leftover_money // cheapest
            ans = max(ans, items_gained + extra_items)

        return ans