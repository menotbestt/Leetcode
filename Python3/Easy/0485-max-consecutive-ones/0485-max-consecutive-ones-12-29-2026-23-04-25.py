class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        m = 0
        cnt = 0
        for i in nums:
            if i:
                cnt += 1
            else:
                cnt = 0
            m = max(m,cnt)
        return m
