# Runtime: 0 ms
# Memory: 21.3 MB

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        arr = []
        i = 0
        n = len(intervals)
        while i < n and intervals[i][1] < newInterval[0]:
            arr.append(intervals[i])
            i+=1
        
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(intervals[i][0],newInterval[0])
            newInterval[1] = max(intervals[i][1],newInterval[1])
            i+=1
        
        arr.append(newInterval)

        while i < n:
            arr.append(intervals[i])
            i+=1

        return arr