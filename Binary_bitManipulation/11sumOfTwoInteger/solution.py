class Solution:
    def getSum(self, a: int, b: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, a, b, expected):
        sol = Solution()
        result = sol.getSum(a, b)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = a:{a}, b:{b} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        (1, 2, 3),
        (2, 3, 5),
        (-1, 1, 0),
        (-2, 3, 1),
        (0, 0, 0),
        (-1, -1, -2)
    ]
    
    passed_count = 0
    for i, (a, b, expected) in enumerate(test_cases):
        if run_test(i + 1, a, b, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
