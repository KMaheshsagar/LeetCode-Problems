class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        d={i:[] for i in range(n)}
        for u,v in edges:
            d[u].append(v)
            d[v].append(u)
        q=[source]
        v={source}
        while q:
            data=q.pop(0)
            if data==destination:
                return True
            for i in d[data]:
                if i not in v:
                    q.append(i)
                    v.add(i)
        return False