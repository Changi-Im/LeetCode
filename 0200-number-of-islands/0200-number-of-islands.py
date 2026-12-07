class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """

        self.row = len(grid)
        self.col = len(grid[0])
        cnt = 0
        for y in range(self.row):
            for x in range(self.col):
                if grid[y][x] == '1':
                    cnt += 1
                    self.dfs(grid, y, x)
        
        return cnt

    def dfs(self, grid, y, x):
        if y < 0 or x < 0 or y >= self.row or x >= self.col:
            return
        if grid[y][x] == '0':
            return
        
        grid[y][x] = '0'

        self.dfs(grid, y, x-1)
        self.dfs(grid, y, x+1)
        self.dfs(grid, y-1, x)
        self.dfs(grid, y+1, x)
