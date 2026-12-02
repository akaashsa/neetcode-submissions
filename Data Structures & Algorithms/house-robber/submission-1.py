from collections import defaultdict
class Solution:
    def rob(self, nums: List[int]) -> int:
        

        money= defaultdict(int)

        def maxAmount(n):
             i = 0
             while i<n:
                
                if i == 0:
                    money[i] = nums[i]
                elif i==1:
                    money[i] = max(nums[0],nums[1])
                else:
                    money[i] = max(nums[i] + money[i-2],money[i-1])
                

                i+=1
        
        maxAmount(len(nums))
        return money[len(nums)-1]



        
            
