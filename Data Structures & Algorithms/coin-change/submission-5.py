class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {amount : 0}
        def recursion(total):
            if total > amount:
                return float('inf')
            if total in cache:
                return cache[total]

            minimum = float('inf')
            for coin in coins:
                minimum = min(minimum, recursion(total + coin))
            cache[total] = 1 + minimum
            return cache[total]
        
        res = recursion(0)
        if res >= float('inf'):
            return -1
        else:
            return res