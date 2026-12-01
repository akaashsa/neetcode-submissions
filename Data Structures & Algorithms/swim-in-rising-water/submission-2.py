class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        

        min_heap = [(grid[0][0],(0,0))]
        visited = set()
        total_time = grid[0][0]
        direction = [(1,0),(0,1),(-1,0),(0,-1)]
        while min_heap:
            t,(r,c) = heapq.heappop(min_heap)
            if (r,c) in visited:
                continue
            total_time = max(total_time,grid[r][c])
            visited.add((r,c))
            if r == len(grid)-1 and c==len(grid[0])-1:
                break

            for dr,dc in direction :
                if 0<=r+dr<len(grid) and 0<=c+dc<len(grid[0]) and (r+dr,c+dc) not in visited:
                    heapq.heappush(min_heap,(grid[r+dr][c+dc],(r+dr,c+dc))) 
            

                    

        
        return total_time


