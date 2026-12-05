class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        n = len(nums)
        for right in range(1, n):
            if nums[right] == nums[right-1]:
                return True
        return False