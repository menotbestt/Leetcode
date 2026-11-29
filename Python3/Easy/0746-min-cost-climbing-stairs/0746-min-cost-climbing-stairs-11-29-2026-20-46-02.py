class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        dp = [0] * (n+1)
        p1,p2=0,0
        for i in range(2,n+1):
            temp = p1
            p1 = min(cost[i-1] + p1, cost[i-2] + p2)
            p2 = temp
        return p1