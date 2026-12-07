class Solution:
    def __init__(self):
        self.benc = {}

    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
        if str(nums) in self.benc:
            return self.benc[str(nums)]
        val = max(nums[0] + self.rob(nums[2:]), self.rob(nums[1:]))
        self.benc[str(nums)] = val
        return val
