class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        count = []
        for num in nums:
            freq[num] = 1 + freq.get(num,0)
        for n, f in freq.items():
            count.append([f,n])
        count.sort()
        res = []
        for i in range(k):
            res.append(count.pop()[1])
        return res
        