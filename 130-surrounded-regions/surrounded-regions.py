from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        edges = []
        circles = []

        for i in range(rows):
            for j in range(cols):
                if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
                    edges.append((i, j))
                if board[i][j] == 'O':
                    circles.append((i, j)) 
        

        def bfs(start):
            r, c = start
            if board[r][c] == 'X':
                return 
            q = deque()
            q.append(start)
            region = set() 

            while q:
                r, c = q.popleft()
                region.add((r,c))
                for direction in directions:
                    dr, dc = direction
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 'O' and (nr, nc) not in region:
                        region.add((nr, nc))
                        q.append((nr,nc))
            for edge in edges:
                if edge in region:
                    return 
            for r, c in region:
                board[r][c] = 'X'
            return 
        
        for circle in circles:
            bfs(circle)
        
        return 


