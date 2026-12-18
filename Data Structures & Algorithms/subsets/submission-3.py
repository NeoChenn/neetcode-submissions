class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        attempt = []
        def bt(i): 
            if i == len(nums):
                res.append(attempt.copy())
                return

            attempt.append(nums[i])
            bt(i + 1)
            attempt.pop()
            bt(i + 1)
        
        bt(0)
        return res