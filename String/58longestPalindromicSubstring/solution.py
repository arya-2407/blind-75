class Solution:
    def longestPalindrome(self, s: str) -> str:
        pass

if __name__ == '__main__':
    def run_test(i, s, expected_list):
        sol = Solution()
        result = sol.longestPalindrome(s)
        
        # There can be multiple valid answers of same length
        # expected_list contains all valid answers
        status = "✅" if result in expected_list else "❌"
        print(f"Test {i}: input = '{s}' : {status}")
        
        if result not in expected_list:
            print(f"Got:\n{result}\nExpected one of:\n{expected_list}")
        print("==========================")
        return result in expected_list

    # Test Cases
    test_cases = [
        ("babad", ["bab", "aba"]),
        ("cbbd", ["bb"]),
        ("a", ["a"]),
        ("ac", ["a", "c"]),
        ("bb", ["bb"])
    ]
    
    passed_count = 0
    for i, (s, expected_list) in enumerate(test_cases):
        if run_test(i + 1, s, expected_list):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
