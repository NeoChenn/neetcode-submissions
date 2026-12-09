class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        A number is the start of a sequence if num - 1 is not in the set.
        traverse through nums. if num - 1 not in set, count consecutives by looking up num + 1 in set
        have another set with "found nums" and skip if the journey finds another one
        """
        longest = 0
        numsSet = set(nums)
        found = set()
        for n in nums:
            if n in found:
                continue
            if n - 1 not in numsSet:
                curr = n
                while curr in numsSet:
                    found.add(curr)
                    curr += 1
                longest = max(longest, curr - n)
        return longest