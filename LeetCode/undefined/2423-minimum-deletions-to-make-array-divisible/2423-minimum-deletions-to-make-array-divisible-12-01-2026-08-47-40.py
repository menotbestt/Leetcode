class Solution:
    def minOperations(self, nums: List[int], numsDivide: List[int]) -> int:
        cur = 0
        for i in numsDivide:
            cur = gcd(cur,i)
        mn = inf

        for i in nums:
            if not cur % i:
                mn = min(mn, i)
        res = 0
        for i in nums:
            if i < mn:
                res += 1
        return -1 if len(nums) == res else res