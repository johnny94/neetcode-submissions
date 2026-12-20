class Solution:
    def trap(self, height: List[int]) -> int:
        len_height = len(height)
        l_max = [0] * len_height
        r_max = [0] * len_height

        l_max[0] = height[0]
        r_max[-1] = height[-1]

        for i in range(1, len_height):
            l_max[i] = max(height[i], l_max[i - 1])
        
        for i in range(len_height - 2, -1, -1):
            r_max[i] = max(height[i], r_max[i + 1])
        
        answer = 0
        for i in range(len_height):
            answer += min(l_max[i], r_max[i]) - height[i]
        
        return answer