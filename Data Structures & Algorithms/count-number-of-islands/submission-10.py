class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # dfs, start dfs from a valid 1, then mark all adjacent 1s as 0, stop when no 1 in neighbors.
        res = 0
        rows, cols = len(grid), len(grid[0])
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
                return
            grid[r][c] = '0'
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                dfs(nr, nc)
            return
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '1':
                    dfs(i, j)
                    res += 1
        return res
