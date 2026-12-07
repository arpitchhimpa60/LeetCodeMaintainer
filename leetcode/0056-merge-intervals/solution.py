# Runtime: 9 ms
# Memory: 23.2 MB

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        arr = []
        i = 0
        n = len(intervals)
        while i < n:
            left = intervals[i][0]
            right = intervals[i][1]
            i+=1

            while i < n and intervals[i][0] <= right:
                right = max(right,intervals[i][1])
                i+=1

            arr.append([left,right])

        return arr
        