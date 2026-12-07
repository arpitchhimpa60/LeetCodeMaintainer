# Runtime: 3 ms
# Memory: 20.8 MB

class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        dp = [[0]*n for _ in range(n)]
        dp[0][0] = triangle[0][0]
        for i in range(1,n):
            for j in range(i+1):
                below = dp[i-1][j] if j<i else float('inf')
                right = dp[i-1][j-1] if j>0 else float('inf')

                dp[i][j] = triangle[i][j] + min(below,right)
        # print(dp)
        return min(dp[n-1])
        