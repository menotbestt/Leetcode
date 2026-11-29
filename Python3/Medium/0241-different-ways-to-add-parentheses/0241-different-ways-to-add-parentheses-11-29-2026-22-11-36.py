class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:
        @cache
        def solve(s):
            res = []
            SYM = '+-*'
            found = False
            for idx in range(len(s)):
                if s[idx] in SYM:
                    found = True
                    lres = solve(s[:idx])
                    rres = solve(s[idx+1:])

                    for i in lres:
                        for j in rres:
                            if s[idx] == '-':
                                res += [i-j]
                            elif s[idx] == '+':
                                res += [i+j]
                            else:
                                res += [i*j]
            if not found:
                return [int(s)]
            return res
        return solve(expression)
