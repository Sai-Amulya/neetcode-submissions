class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        heap = []
        freq = {}
        for n in nums:
            freq[n] = 1+freq.get(n,0)
        for n,f in freq.items():
            heapq.heappush(heap,[f,n])
            if len(heap) > k:
                heapq.heappop(heap)
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
        