class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dictSet = set(wordDict)
        memo = [-1] * len(s)

        def dp(i):
            if i == len(s):
                return True
            
            if memo[i] != -1:
                return True if memo[i] == 1 else False
            
            for length in range(1, len(s) - i + 1):
                if s[i:i + length] in dictSet and dp(i + length):
                    memo[i] = 1
                    return True
            
            memo[i] = 0
            return False
        
        return dp(0)