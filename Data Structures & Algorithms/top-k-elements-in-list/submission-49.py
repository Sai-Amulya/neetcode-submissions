class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = 1+freq.get(num,0)
        array = [[] for i in range(len(nums)+1)]
        for n,f in freq.items():
            array[f].append(n)
        res = []
        for i in range(len(array)-1,0,-1):
            for n in array[i]:
                res.append(n)
                if len(res) == k:
                    return res  