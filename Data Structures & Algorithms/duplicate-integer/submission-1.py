class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ans = False
        nums.sort()
        for idx in range(0, len(nums) - 1):
            if nums[idx] == nums[idx+1]:
                ans = True
        return ans