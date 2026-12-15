class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        count = []
        res = []
        for num in nums:
            freq[num] += 1
        for key,val in freq.items():
            count.append([val,key])
        count.sort()
        for i in range(k):
            res.append(count.pop()[1])
        return res
        

        