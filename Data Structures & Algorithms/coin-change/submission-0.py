class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        result = [amount + 1 for i in range(amount + 1)]
        result[0] = 0

        for a in range(1, amount + 1):
            for coin in coins:
                if coin <= a:
                    result[a] = min(result[a], result[a - coin] + 1)
        
        return -1 if result[amount] == amount + 1 else result[amount]
