class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        bfs = deque()
        rows, cols = len(grid), len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    bfs.append((r, c))
        
        INF = 2147483647
        while bfs:
            r, c = bfs.popleft()
            
            for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] == INF:
                        grid[nr][nc] = grid[r][c] + 1
                        bfs.append((nr, nc))
            