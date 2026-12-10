class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}
        for a,b in reversed(operations):
            d[a] = d.get(b,b)
        return [d.get(i,i) for i in nums]
