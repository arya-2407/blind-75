from typing import List

class Solution:
    def countBits(self, n: int) -> List[int]:
        pass

if __name__ == '__main__':
    def run_test(i, n, expected):
        sol = Solution()
        result = sol.countBits(n)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {n} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        (2, [0, 1, 1]),
        (5, [0, 1, 1, 2, 1, 2]),
        (0, [0]),
        (8, [0, 1, 1, 2, 1, 2, 2, 3, 1])
    ]
    
    passed_count = 0
    for i, (n, expected) in enumerate(test_cases):
        if run_test(i + 1, n, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
