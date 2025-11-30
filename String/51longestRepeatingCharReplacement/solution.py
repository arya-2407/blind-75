class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, s, k, expected):
        sol = Solution()
        result = sol.characterReplacement(s, k)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = s:'{s}', k:{k} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("AAAA", 2, 4),
        ("AAAB", 0, 3),
        ("AABA", 0, 2)
    ]
    
    passed_count = 0
    for i, (s, k, expected) in enumerate(test_cases):
        if run_test(i + 1, s, k, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
