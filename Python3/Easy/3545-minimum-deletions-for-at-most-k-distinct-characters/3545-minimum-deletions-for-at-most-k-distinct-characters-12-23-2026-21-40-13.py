class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        h = [0]*26
        for i in s:
            h[ord(i) - ord('a')] += 1
        
        h = sorted([i for i in h if i])
        cnt = 0
        while len(h) > k:
            cnt += h[0]
            h.pop(0)
        return cnt