# Bucket sort - freq into hashmap - move to array with freq index - return from last till k elements in the result
# Remember each index of the bucket is also a list
# O(n+n+k), O(n+n+k)
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqmap = {}
        for num in nums:
            freqmap[num] = 1+freqmap.get(num,0)
        count = [[] for i in range(len(nums)+1)] # Remember +1 as 0th in bucket does not count
        for key,val in freqmap.items():
            count[val].append(key)
        res = []
        for i in range(len(count)-1,0,-1):
            for num in count[i]:
                res.append(num)
            if len(res) == k:
                break
        return res
            
            




        