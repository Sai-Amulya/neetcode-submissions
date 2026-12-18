class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bucket = [[] for i in range(len(nums)+1)]
        res = []
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1
        for n,f in freq.items():
            bucket[f].append(n)
        for i in range(len(bucket)-1,0,-1):
            for n in bucket[i]:
                res.append(n)
                if len(res) == k:
                    return res
        

        