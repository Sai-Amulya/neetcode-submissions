class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        freq = defaultdict(int)
        count = []
        for num in nums:
            freq[num] += 1
        for n,f in freq.items():
            count.append([f,n])
        count.sort()
        for i in range(len(count)):
            res.append(count.pop()[1])
            if len(res) == k:
                break
        return res

        