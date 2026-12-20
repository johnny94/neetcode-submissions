class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        bfs = deque()
        rows, cols = len(grid), len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    bfs.append((r, c, 0))
        
        INF = 2147483647
        while len(bfs) != 0:
            cur = bfs.popleft()
            
            for direction in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                next_row = cur[0] + direction[0]
                next_col = cur[1] + direction[1]
                if 0 <= next_row < rows and 0 <= next_col < cols:
                    if grid[next_row][next_col] != -1 \
                        and grid[next_row][next_col] != 0 \
                        and grid[next_row][next_col] == INF:
                        grid[next_row][next_col] = cur[2] + 1
                        bfs.append((next_row, next_col, cur[2] + 1))
            


        

            

        