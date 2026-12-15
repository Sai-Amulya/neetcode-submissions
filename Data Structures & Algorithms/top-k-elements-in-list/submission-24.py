class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        heap = []
        res = []
        for num in nums:
            freq[num] += 1
        for key,val in freq.items():
            heapq.heappush(heap,[val,key])
            if len(heap) > k:
                heapq.heappop(heap)
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
        