class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        answer = []
        nums.sort()

        def dfs(index: int, subset: List[int]):
            if index >= len(nums):
                answer.append(subset[:])
                return
            
            subset.append(nums[index])
            dfs(index + 1, subset)

            subset.pop()
            while index + 1 < len(nums) and nums[index] == nums[index + 1]:
                index += 1
            
            dfs(index + 1, subset)
        
        dfs(0, [])

        return answer