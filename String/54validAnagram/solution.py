class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        pass

if __name__ == '__main__':
    def run_test(i, s, t, expected):
        sol = Solution()
        result = sol.isAnagram(s, t)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = s:'{s}', t:'{t}' : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "ab", False),
        ("ab", "a", False),
        ("", "", True),
        ("aacc", "ccac", False)
    ]
    
    passed_count = 0
    for i, (s, t, expected) in enumerate(test_cases):
        if run_test(i + 1, s, t, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
