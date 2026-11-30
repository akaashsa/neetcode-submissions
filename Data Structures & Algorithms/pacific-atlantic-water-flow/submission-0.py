class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:


        pacific = {}
        atlantic = {}
        directions = [[-1,0],[1,0],[0,1],[0,-1]]
        ans = []
        
        n = len(grid)
        
        #pacific_start
        def bfs(r,c,visited):

            if (r,c) in visited:
                return visited
            q = deque()
            q.append((r,c))
            visited[(r,c)] = True

            while q:
                row,col = q.popleft()
                for dr,dc in directions:
                    nr,nc = row+dr,col+dc
                    if 0<=nr<len(grid) and 0<=nc<len(grid[0]) and (nr,nc) not in visited and grid[nr][nc]>=grid[row][col]:
                        visited[(nr,nc)] = True
                        q.append((nr,nc))
                        
            
            return visited
        

        for i in range(len(grid)):
            bfs(i,0,pacific)
        
        for j in range(len(grid[0])):
            bfs(0,j,pacific)
        
        for i in range(len(grid)):
            bfs(i,len(grid[0])-1,atlantic)
        
        for j in range(len(grid[0])):
           bfs(len(grid)-1,j,atlantic)

        
        for (i,j) in pacific:
            if (i,j) in atlantic:
                ans.append([i,j])


        return list(ans)
        
                

