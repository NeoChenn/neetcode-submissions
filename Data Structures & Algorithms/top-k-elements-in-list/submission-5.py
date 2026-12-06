class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numToFreq = {}
        for n in nums:
            if n not in numToFreq:
                numToFreq[n] = 0
            numToFreq[n] += 1
        
        h = [(f, n) for n, f in numToFreq.items()]

        heapq.heapify_max(h)
        res = []
        for i in range(k):
            res.append(heapq.heappop_max(h)[1])
        return res