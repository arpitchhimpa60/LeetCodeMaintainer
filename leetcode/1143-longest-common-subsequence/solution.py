# Runtime: 967 ms
# Memory: 52.3 MB

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text1)<len(text2):
            text1,text2 = text2,text1
        m,n = len(text1),len(text2)
        dp = [[-1]*(n+1) for _ in range(m+1)]
        def f(i,j):
            if i<0 or j<0:
                return 0
            if dp[i][j]!=-1: return dp[i][j]
            if text1[i]==text2[j]:
                dp[i][j] = 1 + f(i-1,j-1)
            else:
                dp[i][j] = max(f(i-1,j) , f(i,j-1))
            return dp[i][j]
        return f(m-1,n-1)

        