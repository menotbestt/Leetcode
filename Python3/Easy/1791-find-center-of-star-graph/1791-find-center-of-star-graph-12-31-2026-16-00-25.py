class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        v = set()
        for a,b in edges:
            if a in v:
                return a
            if b in v:
                return b
            v.add(a)
            v.add(b)
        