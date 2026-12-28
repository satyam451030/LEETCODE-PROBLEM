class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        maxwater = 0

        while left < right:
            width = right - left
            depth = min(height[left],height[right])
            area = width * depth
            maxwater = max(maxwater,area)
            if height[left] < height[right]:
                left = left + 1
            else:
                right = right -1
        return maxwater
        