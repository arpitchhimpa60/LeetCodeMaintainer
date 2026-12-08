# Runtime: 143 ms
# Memory: 19.5 MB

class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        from collections import deque
        n = len(grid)
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1
        q = deque()
        q.append([0,0,1])
        grid[0][0] = 1
        directions = [(-1,1) , (0,1) , (1,1) , (-1,0) , (1,0) , (-1,-1) ,(0,-1) , (1,-1)]
        while q:
            r,c,dist = q.popleft()
            if r==n-1 and c == n-1:
                return dist
            for dr,dc in directions:
                nr = dr + r
                nc = dc + c
                if 0<=nr < n and 0<=nc < n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1
                    q.append([nr,nc,dist+1])
        return -1

        