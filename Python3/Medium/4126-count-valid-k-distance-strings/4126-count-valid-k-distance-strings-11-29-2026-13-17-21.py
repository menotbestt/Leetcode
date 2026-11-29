class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        return (pow(26, k, 10**9+7) * pow(25, n-k,10**9+7)) % (10**9+7)