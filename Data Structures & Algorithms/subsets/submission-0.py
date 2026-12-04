class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        curr = []
        ans = []

        i  =0


        def helper(i,curr,ans,nums):
            if i == len(nums):
                ans.append(curr[:])
                return ans
            

            curr.append(nums[i])
            helper(i+1,curr,ans,nums)
            curr.pop()

            helper(i+1,curr,ans,nums)
        
        helper(0,curr,ans,nums)

        return ans