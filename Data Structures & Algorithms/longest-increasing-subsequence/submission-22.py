class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        """
        function returns length of the longest increasing subsequence starting from index i
        """
        memo = {}
        def recursion(i, prev):
            if i >= len(nums):
                return 0
            if (i, prev) in memo:
                return memo[(i, prev)]
            
            if nums[i] > prev:
                memo[(i, prev)] = max(1 + recursion(i + 1, nums[i]), recursion(i + 1, prev))
            else:
                memo[(i, prev)] = recursion(i + 1, prev)
            return memo[(i, prev)]
        return recursion(0, -1001)