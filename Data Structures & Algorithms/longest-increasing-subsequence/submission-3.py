class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        memo = {}

        def dfs(i: int, last: int) -> int:
            if (i, last) in memo:
                return memo[(i, last)]
            if i >= len(nums):
                return 0
            if nums[i] > last:
                res = max(1 + dfs(i + 1, nums[i]), dfs(i + 1, last))
                memo[(i, last)] = res
            else:
                res = dfs(i + 1, last)
                memo[(i, last)] = res
            return res

            
        return dfs(0, float("-inf"))