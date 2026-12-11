class Solution:
    def precedence(self, operand):
        if operand == "/" or operand == "*":
            return 2
        return 1

    def evall(self, a, b, operand):
        if operand == "+": return a + b
        if operand == '-': return a - b
        if operand == "*": return a * b
        return int(a / b) if b != 0 else 0

    def calculate(self, s: str) -> int:
        ostack = []
        nstack = []
        num = ""
        
        for i in range(len(s)):
            char = s[i]
            
            if char.isdigit():
                num += char
            elif char in ['+', '-', '*', '/']:
                if num:
                    nstack.append(int(num))
                    num = ""
                
                while ostack and self.precedence(ostack[-1]) >= self.precedence(char):
                    op = ostack.pop()
                    b = nstack.pop()
                    a = nstack.pop()
                    res = self.evall(a, b, op)
                    nstack.append(res)
                    
                ostack.append(char)
        
        if num:
            nstack.append(int(num))
            
        while ostack and len(nstack) >= 2:
            op = ostack.pop()
            b = nstack.pop()
            a = nstack.pop()
            res = self.evall(a, b, op)
            nstack.append(res)
            
        return nstack[-1] if nstack else 0
