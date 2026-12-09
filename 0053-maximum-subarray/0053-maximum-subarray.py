class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxSum = float('-inf')
        currSum = 0
        for i in range(len(nums)):
            currSum += nums[i]
            if currSum > maxSum:
                maxSum = currSum
            if currSum < 0:
                currSum = 0
        
        return maxSum
            
