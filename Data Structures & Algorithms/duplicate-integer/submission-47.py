class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # for i in range(len(nums)):
        #     for j in range(i+1, len(nums)):
        #         if nums[i] == nums[j]:
        #             return True
        # return False

        # nums.sort()
        # for i in range(1,len(nums)):
        #     if nums[i]==nums[i-1]:
        #         return True
        # return False

        # seen = set()
        # for num in nums:
        #     if num in seen:
        #         return True
        #     seen.add(num)
        # return False

        return len(set(nums)) < len(nums)

'''1. Brute force: compare equality for every pair - O(n^2), O(1)
2. Sorting and compare: sort and check for equality with the previous - O(nlogn+n), O(n)
3. Hashset: check if already in hashset, then add to hashset - O(n+n+n), O(n)
4. Hashset length: check if len of the array and len of hashset are equal - O(n), O(n)'''