# Runtime: 8751 ms
# Memory: 42.9 MB

class MedianFinder:

    def __init__(self):
        self.heap = []

    def addNum(self, num: int) -> None:
        self.heap.append(num)
        self.heap.sort()

    def findMedian(self) -> float:
        if len(self.heap)%2==1:
            return self.heap[len(self.heap)//2]
        else:
            return (self.heap[(len(self.heap)//2) -1 ] + self.heap[(len(self.heap)//2)]) / 2


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()