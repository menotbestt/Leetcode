class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a=b=0
        for i in map(abs,nums):
            if i > a:
                a,b = i,a
            elif i > b:
                b = i
        return a*b*100000