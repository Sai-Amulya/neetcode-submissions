# Prefix & Suffix product
# O(n+n+n), O(n+n+n)
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # n = len(nums)
        # pref = [0] * n
        # suff = [0] * n
        # res = [0] * n
        # pref[0] = suff[n-1] = 1
        # for i in range(1,n):
        #     pref[i] = pref[i-1]*nums[i-1]
        # for i in range(n-2,-1,-1):
        #     suff[i] = suff[i+1]*nums[i+1]
        # for i in range(n):
        #     res[i] = pref[i]*suff[i]
        # return res     

        n = len(nums)
        pref = [1] * n
        suff = [1] * n
        res = [1] * n
        prod = 1
        for i in range(1,n):
            prod *= nums[i-1]
            pref[i] = prod
        prod = 1
        for i in range(n-2,-1,-1):
            prod *= nums[i+1]
            suff[i] = prod
        for i in range(n):
            res[i] = pref[i]*suff[i]
        return res     