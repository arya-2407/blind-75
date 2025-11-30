class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, text1, text2, expected):
        sol = Solution()
        result = sol.longestCommonSubsequence(text1, text2)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = text1:'{text1}', text2:'{text2}' : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("abcde", "ace", 3),
        ("abc", "abc", 3),
        ("abc", "def", 0),
        ("bsbininm", "jmjkbkjkv", 1),
        ("aaee", "ae", 2),
        ("", "abc", 0),
        ("a", "a", 1)
    ]
    
    passed_count = 0
    for i, (text1, text2, expected) in enumerate(test_cases):
        if run_test(i + 1, text1, text2, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
