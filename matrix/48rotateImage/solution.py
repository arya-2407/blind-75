from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        pass

if __name__ == '__main__':
    def run_test(i, matrix, expected):
        sol = Solution()
        matrix_copy = [row[:] for row in matrix]
        sol.rotate(matrix_copy)
        
        status = "✅" if matrix_copy == expected else "❌"
        print(f"Test {i}: input (initial) = {matrix} : {status}")
        
        if matrix_copy != expected:
            print(f"Got:\n{matrix_copy}\nExpected:\n{expected}")
        print("==========================")
        return matrix_copy == expected

    # Test Cases
    test_cases = [
        ([[1,2,3],[4,5,6],[7,8,9]], [[7,4,1],[8,5,2],[9,6,3]]),
        ([[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]], [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]),
        ([[1]], [[1]]),
        ([[1,2],[3,4]], [[3,1],[4,2]])
    ]
    
    passed_count = 0
    for i, (matrix, expected) in enumerate(test_cases):
        if run_test(i + 1, matrix, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
