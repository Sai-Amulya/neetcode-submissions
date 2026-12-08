# Elegant code for division
# Division - if n then prod else zeros+=1, if zeros>1 - return 0 in res, 
# for each num, if zeros, then res[i] is 0 if num else prod,
# if no zeros, then prod//num in res. 
# O(n+n), O(n)
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zeros = 1, 0
        res = [0] * len(nums)
        for num in nums:
            if num:
                prod *= num
            else: zeros += 1
        if zeros > 1: return res
        for i, num in enumerate(nums):
            if zeros:
                res[i] = 0 if num else prod
            else:
                res[i] = prod//num
        return res

            
        