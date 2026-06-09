import unittest
import sys
import os

# Add the current directory to sys.path to allow importing solution
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from solution import Solution


class TestSolution(unittest.TestCase):
    def setUp(self):
        self.sol = Solution()

    def is_valid_subset(self, subset, original_nums):
        if not subset:
            return True
        # All elements must be in original_nums
        original_set = set(original_nums)
        for x in subset:
            if x not in original_set:
                return False
        # All pairs must be divisible
        for i in range(len(subset)):
            for j in range(i + 1, len(subset)):
                if subset[i] % subset[j] != 0 and subset[j] % subset[i] != 0:
                    return False
        return True

    def test_example1(self):
        nums = [1, 2, 3]
        result = self.sol.largestDivisibleSubset(nums)
        self.assertTrue(self.is_valid_subset(result, nums))
        self.assertIn(len(result), [2])

    def test_example2(self):
        nums = [1, 2, 4, 8]
        result = self.sol.largestDivisibleSubset(nums)
        self.assertTrue(self.is_valid_subset(result, nums))
        self.assertEqual(len(result), 4)

    def test_single_element(self):
        nums = [1]
        result = self.sol.largestDivisibleSubset(nums)
        self.assertTrue(self.is_valid_subset(result, nums))
        self.assertEqual(len(result), 1)

    def test_complex_case(self):
        nums = [4, 8, 10, 240]
        result = self.sol.largestDivisibleSubset(nums)
        self.assertTrue(self.is_valid_subset(result, nums))
        self.assertEqual(len(result), 3)

    def test_empty(self):
        nums = []
        result = self.sol.largestDivisibleSubset(nums)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
