class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        variable sliding window that contains only one distinct character with at most k replacements
        window satisfies such condition iff windowSize - mostFreq <= k
        """
        res = 1
        l = 0
        charToFreq = {}
        for r in range(len(s)):
            if s[r] not in charToFreq:
                charToFreq[s[r]] = 0
            charToFreq[s[r]] += 1
            while (r - l + 1) - max(charToFreq.values()) > k:
                charToFreq[s[l]] -= 1
                if charToFreq[s[l]] == 0:
                    charToFreq.pop(s[l])
                l += 1
            res = max(res, r - l + 1)
        return res