class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        rows = len(text1)
        cols = len(text2)
        dp = [0] * (cols + 1)

        for r in range(1, rows + 1):
            prev = 0
            for c in range(1, len(dp)):
                temp = dp[c]
                if text1[r - 1] == text2[c - 1]:
                    dp[c] = prev + 1
                else:
                    dp[c] = max(dp[c], dp[c - 1])
            
                prev = temp
        
        return dp[cols]