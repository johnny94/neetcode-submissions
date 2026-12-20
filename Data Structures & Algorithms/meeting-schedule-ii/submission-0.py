"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        count = []
        for i in intervals:
            count.append([i.start, 1])
            count.append([i.end, -1])

        count.sort(key=lambda x: (x[0], x[1]))

        answer, counter = 0, 0
        for c in count:
            counter += c[1]
            answer = max(answer, counter)
        
        return answer