class Solution(object):
    def maxAreaOfIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        self.row = len(grid)
        self.col = len(grid[0])
        ans = 0
        for y in range(self.row):
            for x in range(self.col):
                if grid[y][x] == 1:
                    cnt = self.dfs(grid, y, x, 0)
                    ans = max(ans, cnt)
        return ans
    
    def dfs(self, grid, y, x, cnt):
        if y < 0 or x < 0 or y >= self.row or x >= self.col:
            return cnt
        if grid[y][x] == 0:
            return cnt

        grid[y][x] = 0
        cnt += 1

        cnt += self.dfs(grid, y, x-1, 0)
        cnt += self.dfs(grid, y, x+1, 0)
        cnt += self.dfs(grid, y-1, x, 0)
        cnt += self.dfs(grid, y+1, x, 0)

        return cnt