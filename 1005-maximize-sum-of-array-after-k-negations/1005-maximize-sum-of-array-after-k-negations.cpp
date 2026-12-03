class Solution {
public:
    int largestSumAfterKNegations(vector<int>& nums, int k) {
        sort(nums.begin(), nums.end());
        int n = nums.size();
        int sum = 0;
      for (int i = 0; i < n && k > 0; i++) {
            if (nums[i] < 0) {
                nums[i] = -nums[i];
                k--;
            }
        }
        sort(nums.begin(), nums.end());
        if (k % 2 == 1) {
            nums[0] = -nums[0];
        }
        for(int i = 0;i < n;i++){
           sum += nums[i];
        }
        return sum;
    }
};

