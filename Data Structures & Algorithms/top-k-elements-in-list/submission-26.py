class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        bucket = [[] for i in range(len(nums)+1)]
        res = []
        for num in nums:
            freq[num] = 1+freq.get(num,0)
        for key,val in freq.items():
            bucket[val].append(key)
        for i in range(len(bucket)-1,0,-1):
            # for j in range(len(bucket[i])):
            #     res.append(bucket[i].pop())
            for num in bucket[i]:
                res.append(num)
            if len(res) == k:
                return res
            


        