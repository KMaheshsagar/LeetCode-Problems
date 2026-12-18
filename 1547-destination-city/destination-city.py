class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        q=[paths[0][0]]
        visited={paths[0][0]}
        while q:
            data=q.pop()
            for u, v in paths:
                if u==data:
                    if v not in visited:
                        q.append(v)
                        visited.add(v)
        return data