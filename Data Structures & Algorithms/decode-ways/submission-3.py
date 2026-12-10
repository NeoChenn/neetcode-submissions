class Solution:
    def numDecodings(self, s: str) -> int:
        """
        101267 -> 10 1 2 6 7, 10 12 6 7, 10 1 26 7
        invidivual numbers between 1 - 27
        bt function takes index i as parameter, and either one or two numbers from i
        two numbers can only be taken if num in set AND i < len(s) - 2
        if i == len(s), that's one way
        return false if i >= len(s) or if num not in set
        """
        exists = set([str(i) for i in range(1, 27)])
        memo = {len(s):1}

        def bt(i):
            if i in memo:
                return memo[i]

            count = 0
            if s[i] in exists:
                count += bt(i + 1)
            if i < len(s) - 1 and s[i] + s[i + 1] in exists:
                count += bt(i + 2)
            memo[i] = count
            return count

        return bt(0)