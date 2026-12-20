class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        memo = {}
        dictSet = set(wordDict)

        def dp(i):
            answer = []
            if i == len(s):
                answer.append("")
                return answer
            
            if i in memo:
                return memo[i]
            
            for length in range(1, len(s) - i + 1):
                prefix = s[i:i+length]
                if prefix in dictSet:
                    sub_problem = dp(i + length)
                    for sub in sub_problem:
                        if len(sub) == 0:
                            answer.append(prefix)
                        else:
                            answer.append(prefix + ' ' + sub)
            
            memo[i] = answer
            return answer
        
        return dp(0)