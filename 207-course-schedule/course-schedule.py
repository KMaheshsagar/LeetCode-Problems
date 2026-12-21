class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph={i:[] for i in range(numCourses)}
        indegree=[0]*numCourses
        for i in range(len(prerequisites)):
            graph[prerequisites[i][1]].append(prerequisites[i][0])
        for u in graph:
            for v in graph[u]:
                indegree[v]+=1
        q=[]
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        visited_count=0
        while q:
            data=q.pop(0)
            visited_count+=1
            for i in graph[data]:
                indegree[i]-=1
                if indegree[i]==0:
                    q.append(i)
        return visited_count==numCourses