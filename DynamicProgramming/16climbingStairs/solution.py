class Solution:
    def climbStairs(self, n: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, n, expected):
        sol = Solution()
        result = sol.climbStairs(n)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {n} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        (2, 2),
        (3, 3),
        (5, 8),
        (1, 1),
        (4, 5)
    ]
    
    passed_count = 0
    for i, (n, expected) in enumerate(test_cases):
        if run_test(i + 1, n, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
