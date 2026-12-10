class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        Observations:
        1. The array is split into two ordered subarrays
        2. smallest = the first element of the right subarray
        3. To know what "side" we're in, nums[0] > every value in the right subarray is helpful
        4. If we're on the left side, smallest is on the right
        5. If we're on the right side, smallest is on the left, OR we've found it
        """
        smallest = nums[0]
        if nums[-1] > smallest:
            return smallest
        
        l, r = 0, len(nums) - 1
        while l <= r:
            mid = (l + r) // 2
            if nums[mid] < nums[0]:
                smallest = min(smallest, nums[mid])
                r = mid - 1
            else:
                l = mid + 1
        
        return smallest