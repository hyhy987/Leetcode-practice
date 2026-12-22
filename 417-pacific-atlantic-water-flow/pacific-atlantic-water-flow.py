from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Pacific -> Row 0, Last Col   Atlantic -> Last Row, Col 0 
        width = len(heights)
        length = len(heights[0])
        q = deque()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        def bfs(start):
            visited = set(start) 
            q = deque(visited) 
        
            while q:
                r, c = q.popleft()
                for direction in directions:
                    dr, dc = direction
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < width and 0 <= nc < length and heights[nr][nc] >= heights[r][c] and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        q.append((nr, nc))
            return visited
        
        pacific = [(0, i) for i in range(length)] + [(j, 0) for j in range(width)]
        atlantic = [(width - 1, i) for i in range(length)] + [(j, length - 1) for j in range(width)]

        return [list(cell) for cell in bfs(pacific) & bfs(atlantic)]                        


