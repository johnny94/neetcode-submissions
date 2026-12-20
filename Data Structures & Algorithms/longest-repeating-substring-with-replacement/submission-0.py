class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counter = defaultdict(int)
        max_freq = float('-inf')

        left, right = 0, 0
        answer = 0
        while right < len(s):
            c = s[right]
            right += 1
            counter[c] += 1
            max_freq = max(max_freq, counter[c])

            if right - left - max_freq <= k:
                answer = max(answer, right - left)

            while right - left - max_freq > k:
                c = s[left]
                left += 1
                counter[c] -= 1
                max_freq = max(max_freq, counter[c])
        
        return answer