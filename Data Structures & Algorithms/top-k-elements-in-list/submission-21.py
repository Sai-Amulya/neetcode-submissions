class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        heap, res = [], []
        for n in nums:
            freq[n] += 1
        for n,f in freq.items():
            heapq.heappush(heap,[f,n])
            if len(heap) > k:
                heapq.heappop(heap)
        while len(res) < k:
            res.append(heapq.heappop(heap)[1])
        return res

        