class Solution:
    def minOperations(self, nums: List[int], numsDivide: List[int]) -> int:
        cur = gcd(*numsDivide)
        mn = inf

        for i in nums:
            if not cur % i:
                mn = min(mn, i)

        res = 0
        for i,x in enumerate(sorted(nums)):
            if cur % x == 0:
                return i
        return -1
            