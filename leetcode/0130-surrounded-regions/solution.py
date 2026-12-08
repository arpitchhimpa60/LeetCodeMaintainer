# Runtime: 4 ms
# Memory: 22.2 MB

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])
        from collections import deque
        q = deque()
        for i in range(m):
            if board[i][0] == 'O':
                q.append([i,0])
                board[i][0] = '#'
            if board[i][n-1] == 'O':
                q.append([i,n-1])
                board[i][n-1] = '#'

        for i in range(n):
            if board[0][i] == 'O':
                q.append([0,i])
                board[0][i] = '#'
            if board[m-1][i] == 'O':
                q.append([m-1,i])
                board[m-1][i] = '#'
        
        directions = [(-1,0) , (0,-1) , (0,1) , (1,0)]
        while q:
            r,c = q.popleft()
            for dr,dc in directions:
                nr = dr + r
                nc = dc + c
                if 0<=nr<m and 0<=nc<n and board[nr][nc] == 'O':
                    board[nr][nc] = '#'
                    q.append([nr,nc])
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == '#':
                    board[i][j] = 'O'
        return board

        