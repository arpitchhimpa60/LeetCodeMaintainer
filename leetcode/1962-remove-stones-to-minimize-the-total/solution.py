# Runtime: 622 ms
# Memory: 33.9 MB

class Solution:
    def minStoneSum(self, piles: list[int], k: int) -> int:
        import heapq
        heap = [-x for x in piles]
        heapq.heapify(heap)
        for i in range(k):
            a = -heapq.heappop(heap)
            b = a - (a//2)
            heapq.heappush(heap , -b)
        return -sum(heap)

        