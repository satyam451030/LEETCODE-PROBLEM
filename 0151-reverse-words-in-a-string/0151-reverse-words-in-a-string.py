class Solution:
    def reverseWords(self, s: str) -> str:
       word = []
       stack = []

       for c in s:
        if c != " ":
            word.append(c)
        elif word:
            stack.append("".join(word))
            word = []

       if word:
            stack.append("".join(word))

       res = []

       while stack:
        res.append(stack.pop())
          

       return " ".join(res)