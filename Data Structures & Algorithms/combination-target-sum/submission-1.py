class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        answer = []
        subset = []
        nums.sort()

        def dfs(start, target):
            if target == 0:
                answer.append(subset[:])
                return

            for i in range(start, len(nums)):
                if nums[i] > target:
                    return
                    
                subset.append(nums[i])
                dfs(i, target - nums[i])
                subset.pop()
        
        dfs(0, target)

        return answer