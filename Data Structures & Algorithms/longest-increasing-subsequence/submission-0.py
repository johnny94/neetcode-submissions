class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)
        for i in range(1, len(nums)):
            sub = [dp[k] for k in range(i) if nums[i] > nums[k]]
            dp[i] = 1 + max(sub, default=0)
        
        return max(dp, default=0)