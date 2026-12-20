class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])

        def dfs(r, c):
            if not (0 <= r < rows and 0 <= c < cols):
                return
            
            if board[r][c] == 'v' or board[r][c] == 'X':
                return
            
            board[r][c] = 'v'

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                dfs(r + dr, c + dc)
            
        
        for r in range(rows):
            for c in range(cols):
                if r == 0 or c == 0 or r == rows - 1 or c == cols - 1:
                    if board[r][c] == 'O':
                        #board[r][c] = 'v'
                        dfs(r, c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'v':
                    board[r][c] = 'O'   