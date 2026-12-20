class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[0] * (amount + 1) for _ in range(len(coins) + 1)]

        for r in range(len(coins) + 1):
            dp[r][0] = 1
        
        for coin in range(1, len(coins) + 1):
            for a in range(1, amount + 1):
                if a >= coins[coin - 1]:
                    dp[coin][a] = dp[coin - 1][a] + dp[coin][a - coins[coin - 1]]
                else:
                    dp[coin][a] = dp[coin - 1][a]
        
        return dp[-1][-1]