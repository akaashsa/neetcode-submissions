class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:


        visited = set()
        directions = [(-1,0),(0,1),(1,0),(0,-1)]

        def helper(i,r,c):

            print("at ",i," ",r," ",c)

            
            if i ==len(word):
                return True
            

            if (r,c) in visited:
                print("here")
                return False
            

            visited.add((r,c))

            for dr,dc in directions:
                nr,nc = r+dr,c+dc

                if 0<=nr<len(board) and 0<=nc<len(board[0]) and (nr,nc) not in visited and board[nr][nc]==word[i]:
                    
                        
                        if helper(i+1,nr,nc):
                            return True
                        
            visited.remove((r,c))
            
            return False

                
         

        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    if not helper(1,r,c):
                        continue
                    else:
                        return True
        
        return False
