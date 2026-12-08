class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        area is min(height[l], height[r]) * (r - l)
        move the smallest because it is impossible that the area will get any bigger
        """
        l, r = 0, len(heights) - 1
        maximum = 0
        while l < r:
            maximum = max(maximum, min(heights[l], heights[r]) * (r - l))
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

        return maximum