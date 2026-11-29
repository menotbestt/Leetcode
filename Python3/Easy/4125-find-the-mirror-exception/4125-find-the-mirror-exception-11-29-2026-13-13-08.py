class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        for i in nums:
            if int(str(i)[::-1]) not in nums:
                return i

        return -1