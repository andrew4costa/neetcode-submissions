class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = ['+', '-', '*', '/']
        for t in range(len(tokens)):
            if tokens[t] not in operands:
                stack.append(int(tokens[t]))
            else:
                b = stack.pop()
                a = stack.pop()
                if tokens[t] == '+':
                    stack.append(a+b)
                elif tokens[t] == '-':
                    stack.append(a-b)
                elif tokens[t] == '*':
                    stack.append(a*b)
                else:
                    stack.append(int(a/b))
        return stack.pop()        