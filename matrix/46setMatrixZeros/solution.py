from typing import List

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        pass

if __name__ == '__main__':
    def run_test(i, matrix, expected):
        sol = Solution()
        # Deep copy for in-place modification
        matrix_copy = [row[:] for row in matrix]
        sol.setZeroes(matrix_copy)
        
        status = "✅" if matrix_copy == expected else "❌"
        print(f"Test {i}: input (initial) = {matrix} : {status}")
        
        if matrix_copy != expected:
            print(f"Got:\n{matrix_copy}\nExpected:\n{expected}")
        print("==========================")
        return matrix_copy == expected

    # Test Cases
    test_cases = [
        ([[1,1,1],[1,0,1],[1,1,1]], [[1,0,1],[0,0,0],[1,0,1]]),
        ([[0,1,2,0],[3,4,5,2],[1,3,1,5]], [[0,0,0,0],[0,4,5,0],[0,3,1,0]]),
        ([[1]], [[1]]),
        ([[0]], [[0]]),
        ([[1,0]], [[0,0]]),
        ([[1],[0]], [[0],[0]])
    ]
    
    passed_count = 0
    for i, (matrix, expected) in enumerate(test_cases):
        if run_test(i + 1, matrix, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
