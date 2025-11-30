class Solution:
    def minWindow(self, s: str, t: str) -> str:
        pass

if __name__ == '__main__':
    def run_test(i, s, t, expected):
        sol = Solution()
        result = sol.minWindow(s, t)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = s:'{s}', t:'{t}' : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", ""),
        ("aa", "aa", "aa"),
        ("ab", "b", "b"),
        ("ab", "a", "a")
    ]
    
    passed_count = 0
    for i, (s, t, expected) in enumerate(test_cases):
        if run_test(i + 1, s, t, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
