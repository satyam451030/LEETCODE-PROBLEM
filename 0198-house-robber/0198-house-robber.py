class Solution:
    def amount(self,i,nums,dp):
        if i >=len(nums): 
            return 0
        if dp[i] != -1:
            return dp[i]
        take = nums[i] + self.amount(i + 2, nums, dp)
        skip = self.amount(i + 1, nums, dp)
        dp[i] = max(take,skip)
        return dp[i]

    def rob(self, nums: list[int]) -> int:
        dp = [-1] * len(nums)
        return self.amount(0,nums,dp)