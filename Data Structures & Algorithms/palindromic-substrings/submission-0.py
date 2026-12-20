class Solution:
    def countSubstrings(self, s: str) -> int:
        answer = 0
        for i in range(len(s)):
            left = right = i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                answer += 1
                left -= 1
                right += 1
        
        for i in range(len(s)):
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                answer += 1
                left -= 1
                right += 1
        
        return answer
        
