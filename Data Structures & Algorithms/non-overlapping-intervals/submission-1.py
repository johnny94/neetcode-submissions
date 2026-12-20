class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        count = 0
        end = float('-inf')
        for cur in intervals:
            if end <= cur[0]:
                end = cur[1]
            else:
                count += 1
        
        return count
        