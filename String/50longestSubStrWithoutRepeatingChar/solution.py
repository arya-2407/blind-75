class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, s, expected):
        sol = Solution()
        result = sol.lengthOfLongestSubstring(s)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = '{s}' : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("abcabcbb", 3),
        ("bbbbb", 1),
        ("pwwkew", 3),
        ("", 0),
        (" ", 1),
        ("au", 2),
        ("dvdf", 3)
    ]
    
    passed_count = 0
    for i, (s, expected) in enumerate(test_cases):
        if run_test(i + 1, s, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
