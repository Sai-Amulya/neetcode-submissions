# hashmap - record freq -> convert to 2d list - sort and return from last
# O(n+n+nlogn+k), O(n+n+n+k)
# instead of using a loop and checking if len(res) is k, just pop while len(res) < k
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqmap = defaultdict(int)
        freqlist = [] 
        res = []
        for num in nums:
            freqmap[num]+=1
        for key,val in freqmap.items():
            freqlist.append([val,key])
        freqlist.sort()
        for i in range(len(freqlist)-1,-1,-1):
            res.append(freqlist[i][1])
            if len(res) == k:
                break
        return res


        