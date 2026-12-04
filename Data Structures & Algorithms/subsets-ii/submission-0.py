class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        ans = []
        curr = []
        

        def helper(i,ans,curr,nums):

            if  i == len(nums):
                ans.append(curr.copy())
                return

            
            curr.append(nums[i])
            helper(i+1,ans,curr,nums)
            curr.pop()

            while i+1< len(nums) and nums[i]==nums[i+1]:
                i+= 1
            
            helper(i+1,ans,curr,nums)
        

        helper(0,ans,curr,nums)
        return ans