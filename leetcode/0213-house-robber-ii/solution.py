# Runtime: 0 ms
# Memory: 19.4 MB

class Solution:
    def rob(self, nums: list[int]) -> int:
        def fun(arr):
            dp = [-1] * len(arr)
            def f(i):
                if i<0:
                    return 0
                if i==0:
                    return arr[0]
                if dp[i]!=-1: return dp[i]
                tk = arr[i] + f(i-2)
                ntk = f(i-1)
                dp[i] = max(tk,ntk)
                return dp[i]
            return f(len(arr)-1)
        
        arr1 = fun(nums[1:])
        arr2 = fun(nums[:-1])
        if len(nums)==1:
            return nums[0]
        else:
            return max(arr1,arr2)