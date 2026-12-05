class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum,curr= nums[0],0

        for n in nums:
            curr = max(0,curr)
            curr += n
            maxSum = max(curr,maxSum)

        return maxSum