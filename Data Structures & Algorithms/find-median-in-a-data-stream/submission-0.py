class MedianFinder:

    def __init__(self):
        self.min_pq = []
        self.max_pq = []

    def addNum(self, num: int) -> None:
        if len(self.max_pq) == 0:
            heapq.heappush(self.max_pq, -num)
            return
        
        if num > -self.max_pq[0]:
            heapq.heappush(self.min_pq, num)
            if len(self.min_pq) > len(self.max_pq):
                heapq.heappush(self.max_pq, -heapq.heappop(self.min_pq))
        else:
            heapq.heappush(self.max_pq, -num)
            if len(self.max_pq) - len(self.min_pq) > 1:
                heapq.heappush(self.min_pq, -heapq.heappop(self.max_pq))

    def findMedian(self) -> float:
        if len(self.max_pq) == len(self.min_pq):
            return (-self.max_pq[0] + self.min_pq[0]) / 2
        
        return -self.max_pq[0]
        