class Solution:
    def generate(self, n, l, s=""):
        if len(s) == n:
            l.append(s)
            return

        if not s or s[-1] == '1':
            self.generate(n, l, s + '0')
            self.generate(n, l, s + '1')
        else:
            self.generate(n, l, s + '1')

    def validStrings(self, n: int) -> List[str]:
        l = []
        self.generate(n, l)
        return l