class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        max_queue = deque()
        answer = []
        for i in range(len(nums)):
            while len(max_queue) != 0 and max_queue[-1] < nums[i]:
                max_queue.pop()
            
            max_queue.append(nums[i])
            if i >= k - 1:
                answer.append(max_queue[0])
                if nums[i - k + 1] == max_queue[0]:
                    max_queue.popleft()
        
        return answer