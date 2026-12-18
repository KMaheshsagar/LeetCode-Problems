class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        def dfs(start):
            if start in visited:
                return
            visited.add(start)
            for i in rooms[start]:
                dfs(i)
        visited=set()
        dfs(0)
        return len(visited)==len(rooms)
                