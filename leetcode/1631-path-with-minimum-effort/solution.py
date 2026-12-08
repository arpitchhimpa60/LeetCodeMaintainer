# Runtime: 216 ms
# Memory: 20.7 MB

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m = len(heights)
        n = len(heights[0])
        import heapq
        heap = []
        dist = [[float('inf')]*n for _ in range(m)]
        dist[0][0] = 0
        heapq.heappush(heap , (0 , 0 , 0))
        directions = [(-1,0) , (0,-1) , (1,0) , (0,1)]
        while heap:
            efforts , row,col = heapq.heappop(heap)
            if row == m-1 and col == n-1:
                return efforts
            if efforts > dist[row][col]:
                continue
            for dr,dc in directions:
                nr = dr + row
                nc = dc + col
                if 0<=nr<m and 0<=nc<n:
                    diff = abs(heights[row][col] - heights[nr][nc])
                    neweffort = max(diff ,efforts)
                    if neweffort < dist[nr][nc]:
                        dist[nr][nc] = neweffort
                        heapq.heappush(heap , (neweffort , nr , nc))
        