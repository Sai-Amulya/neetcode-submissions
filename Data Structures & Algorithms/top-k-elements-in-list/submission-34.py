class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        count = []
        res = []
        for n in nums:
            freq[n] = 1+freq.get(n,0)
        for i,n in freq.items():
            count.append([n,i])
        count.sort()
        for i in range(len(count)):
            res.append(count.pop()[1])
            if len(res) == k:
                return res