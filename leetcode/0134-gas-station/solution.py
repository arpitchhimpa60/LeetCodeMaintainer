# Runtime: 20 ms
# Memory: 25.8 MB

class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        total = 0
        index = 0
        for i in range(len(gas)):
            total += (gas[i]-cost[i])
            if total <0:
                index = i+1
                total = 0
        return index
        