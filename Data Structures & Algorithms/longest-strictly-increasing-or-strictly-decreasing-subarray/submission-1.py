class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        incr = desc = ans = 1
        for i in range(1,len(nums)):
            if nums[i] > nums[i-1]:
                incr , desc = incr + 1 , 1
            elif nums[i] < nums[i-1]:
                incr , desc = 1 , desc+1
            else:
                incr = desc = 1
            ans = max(ans, incr , desc)
        return ans


        