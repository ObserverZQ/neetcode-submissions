from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # bfs, start bfs from a valid 1, then mark all adjacent 1s as 0, stop when no 1 in neighbors.
        res = 0
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        def bfs(r, c):
            grid[r][c] = '0'
            queue = deque([(r, c)])
            while queue:
                cur_r, cur_c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = cur_r + dr, cur_c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':
                        grid[nr][nc] = '0'
                        queue.append((nr, nc))
            return
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    bfs(i, j)
                    res += 1
        return res
