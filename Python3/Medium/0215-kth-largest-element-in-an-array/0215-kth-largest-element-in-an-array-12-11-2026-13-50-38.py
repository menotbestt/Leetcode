class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        s = nums[:k]
        heapify(s)
        for i in nums[k:]:
            if i > s[0]:   
                heapreplace(s,i)
        return s[0]