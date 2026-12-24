class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freqCount = {}
        for word in words:
            if word not in freqCount:
                freqCount[word] = 0
            freqCount[word] += 1
        
        res = []
        maxHeap = [(-v, k) for k, v in freqCount.items()]
        heapq.heapify(maxHeap)
        for _ in range(k):
            res.append(heapq.heappop(maxHeap)[1])
        return res