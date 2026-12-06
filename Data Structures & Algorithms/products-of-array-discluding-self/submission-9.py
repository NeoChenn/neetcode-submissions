class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        nums = [1, 2, 4, 6]
        a prefix and suffix product array
        prefix = [1, 2, 8, 48]      suffix = [48, 48, 24, 6]
        res = [48, 24 * 1, 6 * 2, 8]
        """
        res = [1] * (len(nums))

        prefix = 1
        for i in range(len(nums) - 1):
            prefix *= nums[i]
            res[i + 1] = prefix
        suffix = 1
        for i in range(len(nums) - 1, 0, -1):
            suffix *= nums[i]
            res[i - 1] *= suffix
        return res