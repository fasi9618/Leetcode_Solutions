from collections import deque

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        q = deque([0])  # Changed from [0] to deque([0])
        visited = [0]

        while q:
            a = q.popleft()
            
            for i in rooms[a]:
                if i not in visited:
                    q.append(i)
                    visited.append(i)
                    
        return len(visited) == len(rooms)
