class Solution:
    def jump(self, nums: list[int]) -> int:
        cnt = 0
        n = len(nums)
        fur = 0
        end = 0
        for i in range(n-1):
            fur = max(fur, i + nums[i])
            if i == end:
                cnt += 1
                end = fur
        return cnt