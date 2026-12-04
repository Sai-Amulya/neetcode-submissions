# hashmap-record freq -> move to heap - pop when len > k and return remaining
# O(n+nlogk+klogk+k), O(n+k+k)
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqmap = {}
        for n in nums:
            freqmap[n] = 1 + freqmap.get(n,0)
        heap = []
        for key in freqmap.keys():
            heapq.heappush(heap,(freqmap[key],key))
            if len(heap) > k:
                heapq.heappop(heap)
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res


        

      

    
        
        


        