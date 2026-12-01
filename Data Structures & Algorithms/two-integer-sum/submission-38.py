class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
        # return []

        # indices = []
        # for i,n in enumerate(nums):
        #     indices.append([n,i]) 
        # indices.sort()
        # i, j = 0, len(indices)-1
        # while i<j:
        #     sum = indices[i][0] + indices[j][0]
        #     if sum < target:
        #         i+=1
        #     elif sum > target:
        #         j-=1
        #     else:
        #         return [min(indices[i][1],indices[j][1]),
        #                 max(indices[i][1],indices[j][1])]
        # return []

        # hashmap = {}
        # for i,n in enumerate(nums):
        #     hashmap[n] = i
        # for i, n in enumerate(nums):
        #     diff = target - nums[i]
        #     if diff in hashmap and hashmap[diff]!=i:
        #         return [i,hashmap[diff]]
        # return [] 

        hashmap = {}
        for i, n in enumerate(nums):
            diff = target - nums[i]
            if diff in hashmap:
                return [hashmap[diff],i]
            hashmap[nums[i]] = i
        return []  
         

''' 1. Brute force: check every pair - O(n^2), O(1)
2. sort: copy to 2d list with original index, sort and move two pointers according to less or greater than the target - O(n+nlogn+n), O(n+n) 
3. hashmap two pass: record indices into hashmap then check if the diff is in this hashmap - O(n+n+n), O(n) 
4. hashmap one pass: check if diff in hashmap, add it to the hashmap - O(n+n), O(n) '''
      