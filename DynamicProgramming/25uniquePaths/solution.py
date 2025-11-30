class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, m, n, expected):
        sol = Solution()
        result = sol.uniquePaths(m, n)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = m:{m}, n:{n} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        (3, 7, 28),
        (3, 2, 3),
        (1, 1, 1),
        (1, 10, 1),
        (10, 1, 1),
        (7, 3, 28)
    ]
    
    passed_count = 0
    for i, (m, n, expected) in enumerate(test_cases):
        if run_test(i + 1, m, n, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
