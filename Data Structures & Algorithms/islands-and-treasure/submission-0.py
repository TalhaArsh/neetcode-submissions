class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        directions = [(1,0), (0,1), (0,-1),(-1,0)]
        visited = set()
        queue = deque()
        r,c = len(grid), len(grid[0])
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 0:
                    queue.append((i,j))

        while queue:
            r,c = queue.popleft()
            for x,y in directions:
                dx,dy = r + x, c + y
                if (dx < 0 or dx >= len(grid) or dy < 0 or dy >= len(grid[0]) or grid[dx][dy] == -1):
                    continue 
                elif (grid[dx][dy] == 2147483647):
                    grid[dx][dy] = grid[r][c] + 1
                    queue.append((dx,dy))



        