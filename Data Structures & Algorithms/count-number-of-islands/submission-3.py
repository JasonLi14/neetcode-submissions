import queue as q

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = [[False for _ in g] for g in grid]
        islands = 0
        grid_h = len(grid)
        grid_w = len(grid[0])
        for i in range(grid_h):
            for j in range(grid_w):
                if not visited[i][j] and grid[i][j] == "1":
                    to_visit = q.Queue()
                    to_visit.put((i, j))
                    while not to_visit.empty():
                        next_i, next_j = to_visit.get()
                        if 0 <= next_i < grid_h and 0 <= next_j < grid_w and not visited[next_i][next_j]:
                            if grid[next_i][next_j] == "1":
                                to_visit.put((next_i, next_j - 1))
                                to_visit.put((next_i, next_j + 1))
                                to_visit.put((next_i - 1, next_j))
                                to_visit.put((next_i + 1, next_j))
                                # Add the surrounding to visit next
                            visited[next_i][next_j] = True
                    islands += 1
        return islands
                    

