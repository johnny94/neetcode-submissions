class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        answer = []
        nums.sort()
        for i, num in enumerate(nums):
            left = i + 1
            right = len(nums) - 1
            while left < right:
                sum = num + nums[left] + nums[right]
                if sum < 0:
                    left = left + 1
                elif sum > 0:
                    right = right - 1
                else:
                    answer.append(sorted([num, nums[left], nums[right]]))
                    left = left + 1
                    right = right - 1
        
        seen = set()
        finalAnswer = []
        for sublist in answer:
            t = tuple(sublist)
            if t not in seen:
                seen.add(t)
                finalAnswer.append(sublist)
        
        return finalAnswer