class Solution:
    def isPalindrome(self, s: str) -> bool:
        pass

if __name__ == '__main__':
    def run_test(i, s, expected):
        sol = Solution()
        result = sol.isPalindrome(s)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = '{s}' : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("A man, a plan, a canal: Panama", True),
        ("race a car", False),
        (" ", True),
        ("ab_a", True), # Some definitions might include underscore or not, usually alphanumeric
                      # LeetCode says: alphanumeric characters. Underscore is not alphanumeric usually.
                      # Wait, python's isalnum() includes numbers and letters. Underscore is NOT.
                      # So ab_a -> aba -> True.
        ("0P", False)
    ]
    
    passed_count = 0
    for i, (s, expected) in enumerate(test_cases):
        if run_test(i + 1, s, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
