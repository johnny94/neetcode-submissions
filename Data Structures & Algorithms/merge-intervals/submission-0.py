class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        answer = []
        curr = intervals[0]
        
        for i in range(1, len(intervals)):
            next_interval = intervals[i]
            if curr[1] >= next_interval[0]:
                curr[1] = max(curr[1], next_interval[1])
            else:
                answer.append(curr)
                curr = next_interval
                
        answer.append(curr)

        return answer