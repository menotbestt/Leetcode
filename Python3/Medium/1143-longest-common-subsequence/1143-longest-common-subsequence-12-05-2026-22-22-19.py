class Solution:
    def longestCommonSubsequence(self, t1: str, t2: str) -> int:
        m, n = len(t1), len(t2)
        dp = [0]*(m)
        res = 0
        for c in t2:
            cur = 0
            for idx, x in enumerate(dp):
                if cur < x:
                    cur = x
                elif c == t1[idx]:
                    dp[idx] = cur + 1
                    res = max(res, cur + 1)
        return res