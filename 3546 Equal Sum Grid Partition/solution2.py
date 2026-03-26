from typing import List


class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        def check_horizontal(g: List[List[int]]) -> bool:
            m, n = len(g), len(g[0])
            if m <= 1:
                return False

            total_sum = sum(sum(row) for row in g)

            # frequencies for the bottom section
            bot_freq = [0] * 100005
            for row in g:
                for val in row:
                    bot_freq[val] += 1

            top_freq = [0] * 100005
            top_sum = 0

            for i in range(m - 1):
                for j in range(n):
                    val = g[i][j]
                    top_freq[val] += 1
                    bot_freq[val] -= 1
                    top_sum += val

                bot_sum = total_sum - top_sum
                diff = abs(top_sum - bot_sum)

                if diff == 0:
                    return True
                if diff > 100000:
                    continue

                if top_sum > bot_sum:
                    if i == 0 or n == 1:
                        candidates = {g[0][0]}
                        if i == 0: candidates.add(g[0][-1])
                        if n == 1: candidates.add(g[i][0])

                        if diff in candidates: return True
                    elif top_freq[diff] > 0:
                        return True

                else:
                    if i == m - 2 or n == 1:
                        candidates = {g[-1][-1]}
                        if i == m - 2: candidates.add(g[-1][0])
                        if n == 1:     candidates.add(g[i + 1][0])

                        if diff in candidates: return True
                    elif bot_freq[diff] > 0:
                        return True

            return False

        if check_horizontal(grid):
            return True

        transposed_grid = [[grid[i][j] for i in range(len(grid))] for j in range(len(grid[0]))]

        return check_horizontal(transposed_grid)