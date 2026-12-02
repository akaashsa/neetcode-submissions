class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:

       memo = {}
       def dp(remaining):
                    if remaining ==0:
                        return 0
                    
                    if remaining<0:

                        return float("inf")

                    if remaining in memo:
                        return memo[remaining]
                    
                    minCoins = float("inf")
                    for c in coins:
                        minCoins = min(minCoins, 1+dp(remaining-c))
                    
                    memo[remaining] = minCoins

                    return minCoins
        

       result = dp(amount)

       return -1 if result == float("inf") else result


        


            
            

                    
                    
                   