class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        zero_cnt = 0
        prod = 1
        res = [0] * n
        for n in nums:
            if n: prod *= n
            else: zero_cnt += 1
        if zero_cnt > 1: return res
        for i,n in enumerate(nums):
            if zero_cnt == 1: res[i] = 0 if n else prod
            elif zero_cnt == 0: res[i] = prod//n
        return res
            
        