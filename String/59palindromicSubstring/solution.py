class Solution:
    def countSubstrings(self, s: str) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, s, expected):
        sol = Solution()
        result = sol.countSubstrings(s)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = '{s}' : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("abc", 3), # a, b, c
        ("aaa", 6), # a, a, a, aa, aa, aaa
        ("abccba", 9), # a, b, c, c, b, a, cc, bccb, abccba
        ("a", 1)
    ]
    
    passed_count = 0
    for i, (s, expected) in enumerate(test_cases):
        if run_test(i + 1, s, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
