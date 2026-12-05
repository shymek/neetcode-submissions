class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        for i, target in enumerate(nums):
            if i > 0 and target == nums[i - 1]:
                continue
            if i > len(nums) - 3:
                break
            lo = i + 1
            hi = len(nums) - 1
            while lo < hi:
                su = nums[lo] + nums[hi] + target
                if su > 0:
                    hi -= 1
                elif su < 0:
                    lo += 1
                else:
                    result.append([target, nums[lo], nums[hi]])
                    lo += 1
                    while nums[lo] == nums[lo - 1] and lo < hi:
                        lo += 1
        return result