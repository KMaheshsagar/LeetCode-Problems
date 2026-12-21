class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph={i:[] for i in range(numCourses)}
        ind=[0]*numCourses
        for i in range(len(prerequisites)):
            graph[prerequisites[i][1]].append(prerequisites[i][0])
        for v in graph:
            for u in graph[v]:
                ind[u]+=1
        q=[]
        for i in range(numCourses):
            if ind[i]==0:
                q.append(i)
        ans=[]
        while q:
            data=q.pop(0)
            ans.append(data)
            for i in graph[data]:
                ind[i]-=1
                if ind[i]==0:
                    q.append(i)
        return ans if len(ans)==numCourses else []
        