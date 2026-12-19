class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        length = 0
        streak = 0
        curr = nums[0]
        nums.sort()
        i = 0
        while i < len(nums):
            if curr != nums[i]:
                curr = nums[i]
                streak = 0
            while i < len(nums) and curr == nums[i]:
                i += 1
            curr += 1
            streak += 1
            length = max(length, streak)
        return length
            

        
        