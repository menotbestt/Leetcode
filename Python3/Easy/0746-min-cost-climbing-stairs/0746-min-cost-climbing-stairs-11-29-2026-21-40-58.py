class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        for i in range(len(cost)-3,-1,-1):
            cost[i] += min(cost[i+1],cost[i+2])
        return min(cost[:2])