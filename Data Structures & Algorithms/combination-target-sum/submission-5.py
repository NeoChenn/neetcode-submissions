class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        attempt = []
        total = 0

        def bt(i):
            nonlocal total
            if total == target:
                res.append(attempt.copy())
                return
            if total > target:
                return
            
            for j in range(i, len(nums)):
                attempt.append(nums[j])
                total += nums[j]
                bt(j)
                total -= nums[j]
                attempt.pop()

        bt(0)
        return res