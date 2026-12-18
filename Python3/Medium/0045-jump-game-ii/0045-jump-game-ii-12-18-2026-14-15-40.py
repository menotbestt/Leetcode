class Solution:
    def jump(self, nums: list[int]) -> int:
        cnt = 0
        n = len(nums)
        dp = [inf] * n
        dp[0] = 0
        for i in range(n):
            if dp[i] == inf:
                continue
            for j in range(i+1,min(n, i + nums[i] + 1)):
                dp[j] = min(dp[i] + 1, dp[j])
        return dp[-1]