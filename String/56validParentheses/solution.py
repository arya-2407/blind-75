class Solution:
    def isValid(self, s: str) -> bool:
        pass

if __name__ == '__main__':
    def run_test(i, s, expected):
        sol = Solution()
        result = sol.isValid(s)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = '{s}' : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("()", True),
        ("()[]{}", True),
        ("(]", False),
        ("([)]", False),
        ("{[]}", True),
        ("[", False),
        ("]", False),
        ("", True)
    ]
    
    passed_count = 0
    for i, (s, expected) in enumerate(test_cases):
        if run_test(i + 1, s, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
