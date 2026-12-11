class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        array, res  = [], []
        for n in nums:
            freq[n] += 1
        for n,f in freq.items():
            array.append([f,n])
        array.sort()
        while len(res) < k:
            res.append(array.pop()[1])
        return res 


        