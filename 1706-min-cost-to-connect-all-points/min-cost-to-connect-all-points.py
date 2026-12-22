import heapq
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n = len(points)
        graph = {i: [] for i in range(n)}
        
        for i in range(n):
            for j in range(i + 1, n):
            
                d = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                

                graph[i].append((d, j))
                graph[j].append((d, i))
                
        visited = set()  
        cost = 0
        min_heap=[(0,0)]
        while len(visited) < n:
            d,u=heapq.heappop(min_heap)
            if u in visited:
              continue
            visited.add(u)
            cost +=d
            for new_d,v in graph[u]:
              if v not in visited:
                heapq.heappush(min_heap,(new_d,v))
            
        return cost
