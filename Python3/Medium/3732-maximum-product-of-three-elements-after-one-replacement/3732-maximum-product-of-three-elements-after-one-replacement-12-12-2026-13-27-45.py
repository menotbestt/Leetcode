class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = [100000]
        nums = list(map(lambda x:abs(x), nums))
        res += [max(nums)]
        nums.remove(max(nums))
        res+=[max(nums)]
        return prod(res)