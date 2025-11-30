from typing import List

class Solution:
    def maxArea(self, height: List[int]) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, height, expected):
        sol = Solution()
        result = sol.maxArea(height)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {height} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
        ([1, 1], 1),
        ([4, 3, 2, 1, 4], 16),
        ([1, 2, 1], 2)
    ]
    
    passed_count = 0
    for i, (height, expected) in enumerate(test_cases):
        if run_test(i + 1, height, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")

