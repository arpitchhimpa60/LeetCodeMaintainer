# Runtime: 11 ms
# Memory: 22.1 MB

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dp = [[0]*n for _ in range(m)]
        print(dp)
        for i in range(n):
            dp[0][i] = grid[0][i] + dp[0][i-1]

        for i in range(1,m):
            dp[i][0] = grid[i][0] + dp[i-1][0]
        
        for i in range(1,m):
            for j in range(1,n):
                below = dp[i-1][j] if i>0 else float('inf')
                right = dp[i][j-1] if j>0 else float('inf')
                dp[i][j] = grid[i][j] + min(below,right)

        return (dp[m-1][n-1])

        