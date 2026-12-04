class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixes = {0: 1}
        result = 0

        curr = 0
        for i, x in enumerate(nums):
            curr = curr + x
            diff = curr - k
            result += prefixes.get(diff, 0)
            prefixes[curr] = prefixes.get(curr, 0) + 1
        return result