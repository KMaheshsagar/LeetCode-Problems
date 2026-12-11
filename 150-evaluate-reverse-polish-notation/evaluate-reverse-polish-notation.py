class Solution:
    def evaluate(self,a,b,operand):
        if operand=='+':
            return a+b
        elif operand=='-':
            return a-b
        elif operand=='*':
            return a*b
        else:
            return a/b
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for i in tokens:
            if i not in ['+','-','*','/']:
                stack.append(int(i))
            else:
                b=stack.pop()
                a=stack.pop()
                res=self.evaluate(a,b,i)
                stack.append(int(res))
        return stack[-1]