from typing import List

class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        total_sum = sum(sum(row) for row in grid)
        if total_sum % 2 != 0:
            return False

        target = total_sum // 2
        m, n = len(grid), len(grid[0])

        # Horizontal cuts
        current_sum = 0
        for i in range(m - 1):
            current_sum += sum(grid[i])
            if current_sum == target:
                return True

        # Vertical cuts
        current_sum = 0
        for j in range(n - 1):
            for i in range(m):
                current_sum += grid[i][j]
            if current_sum == target:
                return True
        return False
