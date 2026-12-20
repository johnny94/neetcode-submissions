class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        answer = []
        subset = []
        def dfs(start, target):
            if target < 0:
                return

            if target == 0:
                answer.append(subset[:])
                return

            for i in range(start, len(nums)):
                subset.append(nums[i])
                dfs(i, target - nums[i])
                subset.pop()
        
        dfs(0, target)

        return answer