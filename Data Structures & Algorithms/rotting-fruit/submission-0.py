class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        bfs = deque()
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    bfs.append((r, c))
                
                if grid[r][c] == 1:
                    fresh += 1

        minutes = 0
        while bfs and fresh > 0:
            size = len(bfs)
            for _ in range(size):
                r, c = bfs.popleft()
                for dr, dc in [(1, 0),(-1, 0),(0, -1),(0, 1)]:
                    nr, nc = r + dr, c + dc
                    
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if grid[nr][nc] == 1:
                            bfs.append((nr, nc))
                            grid[nr][nc] = 2
                            fresh -= 1
            
            minutes += 1
        
        return minutes if fresh == 0 else -1