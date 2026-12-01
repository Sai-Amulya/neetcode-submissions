class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return []
            
        

        











''' 1. Brute force: check every pair
2. sort: copy to 2d list with original index, sort and move two pointers according to less or greater than the target
3. hashmap two pass: record indices into hashmap then check if the diff is in this hashmap
4. hashmap one pass: check if diff in hashmap, add it to the hashmap '''
      