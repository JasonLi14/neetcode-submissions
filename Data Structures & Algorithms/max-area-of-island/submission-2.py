import queue

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = [[False for _ in g] for g in grid]
        grid_h = len(grid)
        grid_w = len(grid[0])
        biggest = 0
        for i in range(grid_h):
            for j in range(grid_w):
                if grid[i][j] == 1 and not visited[i][j]:
                    q = queue.Queue()
                    cur_size = 0
                    q.put((i, j))
                    visited[i][j] = True
                    while not q.empty():
                        next_i, next_j = q.get()
                        #W print(next_i, next_j)
                        if grid[next_i][next_j] == 1:
                            cur_size += 1
                            if next_i > 0 and not visited[next_i - 1][next_j]:
                                q.put((next_i - 1, next_j))
                                visited[next_i - 1][next_j] = True
                            if next_i < grid_h - 1 and not visited[next_i + 1][next_j]:
                                q.put((next_i + 1, next_j))
                                visited[next_i + 1][next_j] = True
                            if next_j > 0 and not visited[next_i][next_j - 1]:
                                q.put((next_i, next_j - 1))
                                visited[next_i][next_j - 1] = True
                            if next_j < grid_w - 1  and not visited[next_i][next_j + 1]:
                                q.put((next_i, next_j + 1))
                                visited[next_i][next_j + 1] = True
                    biggest = max(cur_size, biggest)
        return biggest


                
        