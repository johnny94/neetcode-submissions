class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_queue = deque()
        answer = []
        for i in range(len(nums)):
            while len(max_queue) != 0 and nums[max_queue[-1]] <= nums[i]:
                max_queue.pop()
            
            max_queue.append(i)
            
            if max_queue[0] <= i - k:
                max_queue.popleft()

            if i >= k - 1:
                answer.append(nums[max_queue[0]])
        
        return answer