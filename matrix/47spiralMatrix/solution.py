from typing import List

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        pass

if __name__ == '__main__':
    def run_test(i, matrix, expected):
        sol = Solution()
        result = sol.spiralOrder(matrix)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {matrix} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([[1,2,3],[4,5,6],[7,8,9]], [1,2,3,6,9,8,7,4,5]),
        ([[1,2,3,4],[5,6,7,8],[9,10,11,12]], [1,2,3,4,8,12,11,10,9,5,6,7]),
        ([[1]], [1]),
        ([[1,2]], [1,2]),
        ([[1],[2]], [1,2]),
        ([], [])
    ]
    
    passed_count = 0
    for i, (matrix, expected) in enumerate(test_cases):
        if run_test(i + 1, matrix, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
