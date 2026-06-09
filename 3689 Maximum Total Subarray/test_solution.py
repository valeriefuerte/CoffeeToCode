import sys
import os

# Add the current directory to sys.path to allow importing solution
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from solution import Solution

def test_solution():
    sol = Solution()
    
    # Example 1
    assert sol.maxTotalValue([1, 3, 2], 2) == 4
    
    # Example 2
    assert sol.maxTotalValue([4, 2, 5, 1], 3) == 12
    
    # Edge case: single element
    assert sol.maxTotalValue([10], 5) == 0
    
    # Edge case: all same elements
    assert sol.maxTotalValue([5, 5, 5, 5], 10) == 0
    
    # Large k
    assert sol.maxTotalValue([1, 10], 100000) == 900000
    
    print("All tests passed!")

if __name__ == "__main__":
    test_solution()
