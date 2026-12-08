# Division

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zeros = 0
        n = len(nums)
        res = [0] * n
        prod = 1
        for num in nums:
            if num==0:
                zeros += 1
        if zeros >= 2:
            return res
        elif zeros == 1:
            for i,num in enumerate(nums):
                if num == 0:
                    index = i 
            for i in range(n):
                if i == index:
                    continue
                prod *= nums[i]
            res[index] = prod 
            return res

        else:
            for i in range(n):
                prod *= nums[i]
            for i in range(n):
                res[i] = prod // nums[i]
            return res
        