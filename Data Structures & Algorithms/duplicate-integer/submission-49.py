class Solution:
    def hasDuplicate(self,nums: List[int]) -> bool:
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] == nums[j]:
        #             return True
        # return False

        nums.sort()
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                return True
        return False
    






'''1. Brute force: check every pair
2. sorting: sort and check with prev 
3. hashset: check in hashset and add
4. hashset length: compare hashset length & list length''' 