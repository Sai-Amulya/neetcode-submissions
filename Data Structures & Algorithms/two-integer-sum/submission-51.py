class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = []
        for i, n in enumerate(nums):
            indices.append([n,i])
        indices.sort()
        i,j = 0,len(indices)-1
        while i < j:
            sum = indices[i][0] + indices[j][0]
            if sum == target:
                return [min(indices[i][1],indices[j][1]),
                        max(indices[i][1],indices[j][1])]
            elif sum > target:
                j-=1
            else:
                i+=1
        return []
            

        