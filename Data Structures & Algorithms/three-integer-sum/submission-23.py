class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        triple for loop. for i in range(len(nums) - 2), for j in range(i + 1, len(nums) - 1), for k in range(j + 1, len(nums))
        need to sort to avoid duplicates

        for each n, use two pointers from opposite sides to find two other values that add up to n
        skip repeated n's
        """
        res = []
        nums.sort()
        for i in range(len(nums)):
            if i != 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, len(nums) - 1
            while l < r:
                if nums[i] + nums[l] + nums[r] == 0:
                    res.append([nums[i], nums[l], nums[r]])
                    r -= 1
                    while r >= 0 and nums[r + 1] == nums[r]:
                        r -= 1
                    l += 1
                    while l < len(nums) and nums[l - 1] == nums[l]:
                        l += 1
                elif nums[i] + nums[l] + nums[r] > 0:
                    r -= 1
                    while r >= 0 and nums[r + 1] == nums[r]:
                        r -= 1
                else:
                    l += 1
                    while l < len(nums) and nums[l - 1] == nums[l]:
                        l += 1
        return res
        