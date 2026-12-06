class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        DP:
        recursive function returns maximum amount of money you can rob starting from house i
        You can either not rob this house, or rob this house (next house MUST not be robbed)
        """
        cache = {}

        def recursion(i):
            if i >= len(nums):
                return 0
            if i in cache:
                return cache[i]

            cache[i] = max(nums[i] + recursion(i + 2), recursion(i + 1))
            return cache[i]
        
        return recursion(0)