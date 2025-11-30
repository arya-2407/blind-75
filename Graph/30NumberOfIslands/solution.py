from typing import List

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, grid, expected):
        sol = Solution()
        result = sol.numIslands(grid)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = grid ({len(grid)}x{len(grid[0])}) : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        (
            [
                ["1","1","1","1","0"],
                ["1","1","0","1","0"],
                ["1","1","0","0","0"],
                ["0","0","0","0","0"]
            ], 1
        ),
        (
            [
                ["1","1","0","0","0"],
                ["1","1","0","0","0"],
                ["0","0","1","0","0"],
                ["0","0","0","1","1"]
            ], 3
        ),
        (
            [
                ["0","0","0"],
                ["0","0","0"]
            ], 0
        ),
        (
            [
                ["1","1","1"],
                ["1","1","1"]
            ], 1
        )
    ]
    
    passed_count = 0
    for i, (grid, expected) in enumerate(test_cases):
        # We need to pass a deep copy of grid because the solution might modify it
        grid_copy = [row[:] for row in grid]
        if run_test(i + 1, grid_copy, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
