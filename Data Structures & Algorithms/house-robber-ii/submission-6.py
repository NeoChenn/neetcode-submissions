class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        same as house robber I, but if the first house is robbed, you can't rob the last house
        """
        cache = {}

        if len(nums) == 1:
            return nums[0]

        def recursion(i):
            if i >= len(nums):
                return 0
            if i in cache:
                return cache[i]

            cache[i] = max(nums[i] + recursion(i + 2), recursion(i + 1))
            return cache[i]
        
        a = recursion(1)
        nums.pop()
        cache = {}
        return max(a, recursion(0))