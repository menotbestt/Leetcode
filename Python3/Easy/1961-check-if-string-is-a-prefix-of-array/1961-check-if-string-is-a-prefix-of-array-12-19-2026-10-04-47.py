class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp = ''
        n = len(s)
        for i in words:
            temp += i
            if temp == s:
                return True
            if len(temp) > n:
                return False
        return False