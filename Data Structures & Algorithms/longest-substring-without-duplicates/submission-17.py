class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        domain = set()
        l, longest = 0, 0
        for r in range(len(s)):
            while s[r] in domain:
                domain.remove(s[l])
                l += 1
            domain.add(s[r])
            longest = max(longest, r - l + 1)
        return longest 