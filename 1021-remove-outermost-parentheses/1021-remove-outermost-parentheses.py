class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        stra = []
        sp = 0
        for i in s:
            if i == '(':
                if sp > 0:
                    stra.append(i)
                sp += 1
            else:
                sp -= 1
                if sp > 0:
                    stra.append(i)
        return "".join(stra)