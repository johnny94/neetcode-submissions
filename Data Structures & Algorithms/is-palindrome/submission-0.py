class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            if not self.is_alpha_num(s[left]):
                left += 1
                continue
            
            if not self.is_alpha_num(s[right]):
                right -= 1
                continue
            
            if s[left].lower() != s[right].lower():
                return False
            
            left += 1
            right -= 1
        
        return True
    
    def is_alpha_num(self, c: str) -> bool:
        return (
            'a' <= c <= 'z' or
            'A' <= c <= 'Z' or
            '0' <= c <= '9'
        )
    