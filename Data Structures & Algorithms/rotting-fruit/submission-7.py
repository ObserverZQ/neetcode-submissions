class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # time, starting from 0
        # use bfs for rottening fruits, start from a rotten fruit
        time = 0
        rows = len(grid)
        cols = len(grid[0])
        numOfFresh = 0
        queue = deque([])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        # base case: no fresh fruits, no no rotten fruit
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    numOfFresh += 1
                elif grid[i][j] == 2:
                    queue.append((i, j))
        if numOfFresh == 0:
            return 0
        if len(queue) == 0:
            return -1
        while queue:
            for i in range(len(queue)):
                r, c = queue.popleft()
                print('r, c', r, c)
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr, nc))
                        numOfFresh -= 1
            time += 1
            print('time', time, grid)
        return time - 1 if numOfFresh == 0 else -1
        