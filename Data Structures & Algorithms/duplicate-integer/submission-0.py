class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ans = False
        single_num = set()
        for idx in range(len(nums)):
            single_num.add(nums[idx])
            if len(single_num) != idx+1:
                ans = True
                break
        return ans
        