# Pattern: DP cache
# Time: O(n*t) | Space: O(t)
# Tripped up on: dp of len(amount +1) and store starting from 0 to amount how many ways it takes to get to a.

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount + 1] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], dp[a - c] + 1)
        
        return dp[amount] if dp[amount] != amount + 1 else -1
