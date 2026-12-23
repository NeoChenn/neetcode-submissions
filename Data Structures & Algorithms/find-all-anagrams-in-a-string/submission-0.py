class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        """
        sliding window
        1 hashmap for the window, 1 for p
        """
        if len(p) > len(s):
            return []
        pMap = {}
        windowMap = {}
        for c in p:
            if c not in pMap:
                pMap[c] = 0
            pMap[c] += 1
        for i in range(len(p)):
            if s[i] not in windowMap:
                windowMap[s[i]] = 0
            windowMap[s[i]] += 1

        res = []
        if pMap == windowMap:
            res.append(0)
        for r in range(len(p), len(s)):
            windowMap[s[r - len(p)]] -= 1
            if windowMap[s[r - len(p)]] == 0:
                windowMap.pop(s[r - len(p)])
            if s[r] not in windowMap:
                windowMap[s[r]] = 0
            windowMap[s[r]] += 1
            if pMap == windowMap:
                res.append(r - len(p) + 1)
        return res