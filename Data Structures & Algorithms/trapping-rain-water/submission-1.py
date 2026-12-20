class Solution:
    def trap(self, height: List[int]) -> int:
        l_max, r_max = 0, 0
        left, right = 0, len(height) - 1

        answer = 0
        while left < right:
            l_max = max(l_max, height[left])
            r_max = max(r_max, height[right])

            if l_max < r_max:
                answer += l_max - height[left]
                left += 1
            else:
                answer += r_max - height[right]
                right -= 1
        
        return answer