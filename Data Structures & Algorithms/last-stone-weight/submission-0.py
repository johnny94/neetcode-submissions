class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if len(stones) == 1: return stones[0]

        pq = []
        for stone in stones:
            heapq.heappush(pq, -stone)
        
        while len(pq) > 1:
            stoneMax = -heapq.heappop(pq)
            stoneSecondMax =  -heapq.heappop(pq)
            if stoneMax != stoneSecondMax:
                heapq.heappush(pq, -(stoneMax - stoneSecondMax))
        
        return 0 if len(pq) == 0 else -pq[0]