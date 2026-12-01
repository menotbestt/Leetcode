class Solution:
    def minOperations(self, nums: List[int], numsDivide: List[int]) -> int:
        cur = gcd(*numsDivide)
        res = 0
        for i,x in enumerate(sorted(nums)):
            if cur % x == 0:
                return i
            if x > cur:
                return -1
        return -1
            