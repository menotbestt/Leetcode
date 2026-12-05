class Solution:
    def resultingString(self, s: str) -> str:
        temp = s[0]
        for i in s[1:]:
            if not temp:
                temp = i
            elif abs(ord(i) - ord(temp[-1])) == 1 or 'az' == i+temp[-1] or 'az' == temp[-1] + i:
                temp = temp[:-1]
            else:
                temp += i
        return temp
