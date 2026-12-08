class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs(am: int) -> int:
            if am == 0:
                return 0
            if am in memo:
                return memo[am]
            
            best = float("inf")
            for n in coins:
                if n <= am:
                    best = min(best, 1 + dfs(am - n))
            memo[am] = best
            return best

        result = dfs(amount)
        if result == float("inf"):
            return -1
        return result