class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        return (26**k * 25**(n-k)) % (10**9+7)