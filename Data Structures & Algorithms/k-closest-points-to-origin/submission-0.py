class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        for i, p in enumerate(points):
            distance = p[0]**2 + p[1]**2
            heapq.heappush(pq, (-distance, p))
            if len(pq) > k:
                heapq.heappop(pq)
        
        answer = [p for d, p in pq]
        return answer