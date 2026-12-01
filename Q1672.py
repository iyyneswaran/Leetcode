class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        wealthy = 0
        m = len(accounts)
        for row in accounts:
            curr_wealth = sum(row)
            wealthy = max(curr_wealth, wealthy)
        return wealthy