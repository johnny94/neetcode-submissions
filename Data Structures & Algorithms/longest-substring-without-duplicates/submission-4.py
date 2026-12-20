class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = [-1] * 128
        left = 0
        max_length = 0
        for right, c in enumerate(s):
            ascii_code = ord(c)
            if last_seen[ascii_code] >= left:
                left = last_seen[ascii_code] + 1
            
            max_length = max(max_length, right - left + 1)
            last_seen[ascii_code] = right
        
        return max_length