class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        pq = [-cnt for cnt in count.values()]
        heapq.heapify(pq)

        queue = deque()
        time = 0
        while pq or queue:
            time += 1
            if len(pq) != 0:
                c = abs(heapq.heappop(pq))
                if c > 1:
                    queue.append((c - 1, time + n))
            
            if len(queue) != 0 and queue[0][1] == time:
                heapq.heappush(pq, -queue.popleft()[0])
        
        return time
