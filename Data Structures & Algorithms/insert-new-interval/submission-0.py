class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        answer = []
        inserted = False
        for interval in intervals:
            if inserted or interval[1] < newInterval[0]:
                answer.append(interval)
            elif interval[0] > newInterval[1]:
                answer.append(newInterval)
                answer.append(interval)
                inserted = True
            else:
                newInterval[0] = min(newInterval[0], interval[0])
                newInterval[1] = max(newInterval[1], interval[1])
        
        if not inserted:
            answer.append(newInterval)

        return answer

            
                
        
        
        answer.append(cur)

        return answer
        