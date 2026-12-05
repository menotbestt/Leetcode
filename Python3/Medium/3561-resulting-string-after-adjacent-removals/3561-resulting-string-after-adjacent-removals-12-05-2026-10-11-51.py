class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for i in s:
            if not stack:
                stack += [i]
            elif abs(ord(i) - ord(stack[-1])) == 1 or 'az' == i+stack[-1] or 'az' == stack[-1] + i:
                stack.pop()
            else:
                stack += [i]
        return ''.join(stack)
