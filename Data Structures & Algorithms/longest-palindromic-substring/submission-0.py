class Solution:
    def longestPalindrome(self, s: str) -> str:
        answer = ''
        s_length = len(s)
        for i in range(s_length):
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > len(answer):
                    answer = s[left:right + 1]
                left -= 1
                right += 1
        
        for i in range(s_length):
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > len(answer):
                    answer = s[left:right + 1]
                left -= 1
                right += 1
        
        return answer

