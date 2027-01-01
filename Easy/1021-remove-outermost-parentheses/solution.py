class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ans = []
        c = 0

        for i in s:
            if i == '(':
                c += 1
                if c > 1:
                    ans.append(i)
            else:
                c -= 1
                if c > 0:
                    ans.append(i)

        return "".join(ans)
