class Solution:
    def calculate(self, s):
        stack=[]
        num=0
        result=0
        sign=1
        for i in s: 
            if i.isdigit():
                num=num*10+int(i) 
            elif i=='+':
                result+=sign*num; 
                num=0
                sign=1
            elif i=='-':
                result+=sign*num
                num=0
                sign=-1
            elif i=='(':
                stack.append(result)
                stack.append(sign)
                result=0
                sign=1
            elif i==')':
                result+=sign*num
                num=0
                result*=stack.pop()
                result+=stack.pop()
        return result+sign*num