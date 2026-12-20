class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for c in t:
            if c in need:
                need[c] += 1
            else:
                need[c] = 1
        
        window = {}
        left, right = 0, 0
        start, str_length = 0, len(s) + 1
        valid = 0
        while right < len(s):
            c = s[right]
            right += 1
            if c in need:
                if c in window:
                    window[c] += 1
                else:
                    window[c] = 1
                
                if need[c] == window[c]:
                    valid += 1
            
            while valid == len(need):
                if right - left < str_length:
                    str_length = right - left
                    start = left
                
                c = s[left]
                left += 1
                if c in need:
                    if window[c] == need[c]:
                        valid -= 1
                    window[c] -= 1
        
        return "" if str_length == len(s) + 1 else s[start:(start+str_length)]

        