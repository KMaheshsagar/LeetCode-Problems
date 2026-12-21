class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        safe=[]
        outd=[0]*(len(graph))
        reverse=[[] for _ in range(len(graph))]
        for u in range(len(graph)):
            outd[u]=len(graph[u])
            if outd[u]==0:
                safe.append(u)
            for v in graph[u]:
                reverse[v].append(u)
        ans=[]
        while safe:
              data=safe.pop(0)
              ans.append(data)
              for i in reverse[data]:
                outd[i]-=1
                if outd[i]==0:
                    safe.append(i)
        return sorted(ans)