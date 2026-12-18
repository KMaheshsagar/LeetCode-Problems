class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        indegree=[0]*n
        o=[]
        for u,v in edges:
            indegree[v]+=1
        for i in range(len(indegree)):
            if indegree[i]==0:
                o.append(i)
        return o
            
        