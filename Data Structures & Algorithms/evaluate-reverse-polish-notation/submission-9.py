class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0
        if len(tokens) == 1: return int(tokens[0])
        for i, val in enumerate(tokens):
            if val == "+":
                a = int(stack.pop())
                b = int(stack.pop())
                res = a + b
                stack.append(res)
            elif val == "-":
                a = int(stack.pop())
                b = int(stack.pop())
                res = b - a
                stack.append(res)
            elif val == "*":
                a = int(stack.pop())
                b = int(stack.pop())
                res = a * b
                stack.append(res)
            elif val == "/":
                a = int(stack.pop())
                b = int(stack.pop())
                res = int(b/a)
                stack.append(res)
            else:
                stack.append(val)
            # print(res)
        return res
            
                