class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] == nums[j]:
        #             return True
        # return False

        # nums.sort()
        # for i in range(1,len(nums)):
        #     if nums[i] == nums[i-1]:
        #         return True
        # return False

        # seen = set()
        # for num in nums:
        #     if num in seen:
        #         return True
        #     seen.add(num)
        # return False

        return len(nums) > len(set(nums))
       
    
''' 1. Brute force: check every pair - O(n^2), O(1)
2. Sorting: sort and compare with previous - O(nlogn+n), O(1) or O(n)
3. hashset: loop and check if already in hashset, add to set - O(n+n), O(n)
4. Hashset length: compare lengths of array and hashset - O(n+n), O(n) '''