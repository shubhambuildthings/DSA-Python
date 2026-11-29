class Solution:
    def maxSelectedElements(self, nums: list[int]) -> int:
        dp = {}
        ans = 0

        for num in sorted(nums):
            # Must compute dp[num + 1] before dp[num] to avoid using the same element twice
            dp[num + 1] = dp.get(num, 0) + 1
            dp[num] = dp.get(num - 1, 0) + 1

            ans = max(ans, dp[num], dp[num + 1])

        return ans