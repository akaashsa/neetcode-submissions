class Solution:
    def climbStairs(self, n: int) -> int:
        
        cache= defaultdict(int)
        visited = 0
        def ways(n,visited):
            
            print(n)
            if cache[n]:
                return cache[n]
            if n ==1:
                return 1
            if n ==2 :
                return 2
            

            else:
                cache[n] = ways(n-1,visited)+ways(n-2,visited)
                return cache[n]
        

        return ways(n,visited)