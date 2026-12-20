from functools import cache

class Solution:
    def rob(self, nums: List[int]) -> int:

        @cache
        def dfs(index):
            if index >= len(nums):
                return 0
            
            val = max(nums[index] + dfs(index+2), dfs(index + 1))

            return val
        
        return dfs(0)
        