class Solution:
    def replaceDigits(self, s: str) -> str:
        res = ''
        for i in range(0,len(s)-1,2):
            a = s[i]
            b = int(s[i+1])
            res += a
            temp = ord(a) + b
            res += chr(temp)

        return res + s[-1] if s[-1].isalpha() else res