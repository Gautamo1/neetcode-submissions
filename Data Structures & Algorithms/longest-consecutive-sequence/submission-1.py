class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        ans = 0

        for num in seen:
            if num-1 not in seen:
                curr_num = num
                length = 1

                while num+1 in seen:
                    num += 1
                    length += 1
                ans = max(length, ans)
            
        return ans