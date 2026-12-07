# Runtime: 0 ms
# Memory: 19.3 MB

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        # dp = [[-1]*n for _ in range(m)]
        # dp[m-1][n-1] = 1
        # def f(i,j):
        #     if i>=m or j>=n or i<0 or j<0:
        #         return 0
        #     if obstacleGrid[i][j]==1:
        #         return 0
        #     if dp[i][j]!=-1: return dp[i][j]
        #     right = f(i,j+1)
        #     down = f(i+1,j)
        #     dp[i][j] = right+down
        #     return dp[i][j]
        # return f(0,0)
        dp = [[0]*n for _ in range(m)]
        dp[m-1][n-1] = 1
        if obstacleGrid[0][0]==1 or obstacleGrid[m-1][n-1]==1:
            return 0
        for i in range(m-2,-1,-1):
            if obstacleGrid[i][n-1]==0:
                dp[i][n-1] += dp[i+1][n-1]

        for i in range(n-2,-1,-1):
            if obstacleGrid[m-1][i]==0:
                dp[m-1][i] += dp[m-1][i+1]
        for i in range(m-2,-1,-1):
            for j in range(n-2,-1,-1):
                if obstacleGrid[i][j]==0:
                    dp[i][j] = dp[i+1][j] + dp[i][j+1]
        return dp[0][0]