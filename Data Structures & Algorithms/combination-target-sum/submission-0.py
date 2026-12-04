class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        curr = []
        ans = []

        if not nums:
            return []
        
        nums.sort()
        if nums[0]> target:
            return []
        
        sum = 0
        def helper(i,curr,ans,target,sum):
            if i>=len(nums) or sum > target :
                return 
            
            if sum == target:
                ans.append(curr.copy())
                return
            

            curr.append(nums[i])
            sum += nums[i]
            helper(i,curr,ans,target,sum)
            curr.pop()
            sum -= nums[i]

            helper(i+1,curr,ans,target,sum)

    
        helper(0,curr,ans,target,sum)
        return ans