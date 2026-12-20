class Solution:
    def maxArea(self, heights: List[int]) -> int:
        start, end = 0, len(heights) - 1
        answer = float('-inf')

        while start < end:
            area = min(heights[start], heights[end]) * (end - start)
            answer = max(answer, area)
            if heights[start] >= heights[end]:
                end -= 1
            else:
                start += 1
        
        return answer