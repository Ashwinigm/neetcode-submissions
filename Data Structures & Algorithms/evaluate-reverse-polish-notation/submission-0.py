class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if t in '+-*/':
                if t == "+":
                    stack.append(stack.pop() + stack.pop())
                if t == "-":
                    a, b = stack.pop(), stack.pop()
                    stack.append(b-a)
                if t == "*":
                    stack.append(stack.pop() * stack.pop())
                if t == '/':
                    a,b = stack.pop(), stack.pop()
                    stack.append(int(b/a))
            else:
                stack.append(int(t))

        return stack[0]

        