class MedianFinder:

    def __init__(self):
        # max-heap
        self.small = []
        
        # min-heap
        self.large = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.large, -heapq.heappushpop(self.small, -num))

        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.large) == len(self.small):
            return (-self.small[0] + self.large[0]) / 2
        
        return -self.small[0]
        
        