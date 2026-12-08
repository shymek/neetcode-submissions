class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}

        def dfs(i: int, j: int) -> int:
            if (i, j) in memo:
                return memo[(i, j)]
            if i >= len(word1):
                res = len(word2) - j
                memo[(i, j)] = res
                return res 
            if j >= len(word2):
                res = len(word1) - i
                memo[(i, j)] = res
                return res
            if word1[i] == word2[j]:
                res = 0 + dfs(i+1, j+1)
                memo[(i, j)] = res
                return res
            else:
                # we can
                # 1. insert a new character at index i - so we increment j ?
                # 2. delete current character of word 1. so increment i 
                # 3. replace the character - increment both since they match
                res = min(1 + dfs(i, j+1), 1 + dfs(i+1, j), 1 + dfs(i+1, j+1))
                memo[(i, j)] = res
                return res

        return dfs(0, 0)
