class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros_cnt = 0
        n = len(nums)
        prod = 1
        res = [0] * n
        for n in nums:
            if n:
                prod *= n
            else:
                zeros_cnt += 1
        if zeros_cnt > 1: return res
        for i,n in enumerate(nums):
            if zeros_cnt == 1: 
                res[i] = 0 if n else prod
            else:
                res[i] = prod // n
        return res        