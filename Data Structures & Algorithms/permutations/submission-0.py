class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        answer = []

        def helper(cur_answer, nums):
            if len(nums) == 0:
                answer.append(cur_answer[:])
                return 
            
            for i in range(len(nums)):
                temp = nums[i]
                cur_answer.append(nums[i])
                nums.remove(temp)
                helper(cur_answer, nums)
                nums.insert(i, temp)
                cur_answer.remove(temp)
        
        helper([], nums)

        return answer
