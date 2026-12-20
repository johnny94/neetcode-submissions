class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.pq = []
        self.k = k
        for n in nums:
            heapq.heappush(self.pq, -n)
        

    def add(self, val: int) -> int:
        heapq.heappush(self.pq, -val)
        cache = []
        for i in range(self.k):
            cache.append(heapq.heappop(self.pq))
        
        for i in range(self.k):
            heapq.heappush(self.pq, cache[i])
        
        return -cache[-1]
        
        
        

