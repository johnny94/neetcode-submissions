class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        answer = []
        cache = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in cache:
                answer.append(cache[diff])
                answer.append(i)
                break
            
            cache[nums[i]] = i
        
        return answer