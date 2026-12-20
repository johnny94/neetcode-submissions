class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        counter = {}
        answer = 0

        for num in nums:
            if num in counter:
                continue
            
            left = counter.get(num - 1, 0)
            right = counter.get(num + 1, 0)

            length = left + right + 1

            counter[num] = length
            counter[num + right] = length
            counter[num - left] = length

            answer = max(answer, length)
        
        return answer
