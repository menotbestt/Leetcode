class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        s = sum(nums)
        n = len(nums)
        left = 0
        m = inf
        ans = -1
        for idx, x in enumerate(nums):
            left += x
            dif = abs(left //(idx+1) - (s-left)//max(n-idx-1,1))
            if dif < m:
                m = dif
                ans = idx
        return ans
            