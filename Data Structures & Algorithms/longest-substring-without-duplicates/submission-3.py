class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1: return len(s)

        left = 0
        maxLength = 0
        index = {}
        for i, c in enumerate(s):
            if c in index:
                left = max(left, index[c] + 1)
                
            maxLength = max(maxLength, i - left + 1)
            index[c] = i
        
        return maxLength
        