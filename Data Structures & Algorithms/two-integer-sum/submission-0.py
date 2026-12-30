class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pos = {}
        ans = []
        for idx in range(len(nums)):
            if pos.get(nums[idx], -1) != -1:
                continue
            pos[nums[idx]] = idx
        for idx in range(len(nums)):
            second_num = target - nums[idx]
            if pos.get(second_num, -1) != -1 and pos.get(second_num, -1) != idx:
                if idx < pos.get(second_num):
                    ans = [idx, pos.get(second_num)]
                else:
                    ans = [pos.get(second_num), idx]
        return ans
        