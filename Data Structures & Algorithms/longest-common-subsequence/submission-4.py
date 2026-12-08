class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}

        def dfs(i: int, j: int) -> int:
            result = 0

            if i >= len(text1) or j >= len(text2):
                return 0
            if (i, j) in memo:
                return memo[(i, j)]
            if text1[i] == text2[j]:
                # got a match, adding 1 and moving down the line
                result = 1 + dfs(i+1, j+1)
            else:
                result = max(dfs(i+1, j), dfs(i, j+1))
            memo[(i,j)] = result
            return result
        
        return dfs(0, 0)