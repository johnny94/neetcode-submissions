class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)
        window = defaultdict(int)
        
        left, right = 0, 0
        start, min_length = 0, float('inf')
        valid = 0
        while right < len(s):
            c = s[right]
            right += 1
            if c in need:
                window[c] += 1
                if need[c] == window[c]:
                    valid += 1
            
            while valid == len(need):
                if right - left < min_length:
                    min_length = right - left
                    start = left
                
                c = s[left]
                left += 1
                if c in need:
                    if window[c] == need[c]:
                        valid -= 1
                    window[c] -= 1
        
        return "" if min_length == float('inf') else s[start : start + min_length]

        