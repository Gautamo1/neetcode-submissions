class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}

        for i, num in enumerate(nums):
            toFind = target - num
            if toFind in dic:
                return [dic[toFind], i]
            
            dic[num] = i
        return [-1, -1]