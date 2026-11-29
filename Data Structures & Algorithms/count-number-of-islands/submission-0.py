import sys
sys.setrecursionlimit(10000)

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        if not grid:
            return 0
        visited = [["0" for _ in range(0,len(grid[0]))] for _ in range(0,len(grid))]

        deque = []
        islandCount = 0

        for i in range(0,len(grid)):
            for j in range(0,len(grid[0])):

                if grid[i][j] == "1" and visited[i][j] != "1":
                    self._dfs(i,j,visited,deque,grid)
                    islandCount += 1
        
        return islandCount
        

    def _dfs(self,i,j,visited,deque,grid):
        
        if 0<=i < len(grid) and 0<=j < len(grid[0]) and grid[i][j] == "1" and visited[i][j] != "1":
            visited[i][j] = "1"
            self._dfs(i+1,j,visited,deque,grid)
            self._dfs(i,j+1,visited,deque,grid)
            self._dfs(i-1,j,visited,deque,grid)
            self._dfs(i,j-1,visited,deque,grid)

            return

        else:

            return

        