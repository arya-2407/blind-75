from typing import List

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        pass

if __name__ == '__main__':
    def run_test(i, s, wordDict, expected):
        sol = Solution()
        result = sol.wordBreak(s, wordDict)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = s:'{s}', wordDict:{wordDict} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ("leetcode", ["leet", "code"], True),
        ("applepenapple", ["apple", "pen"], True),
        ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
        ("cars", ["car", "ca", "rs"], True),
        ("aaaaaaa", ["aaaa", "aaa"], True),
        ("", ["a"], True), # Empty string can be formed by taking 0 words? Actually typical constraint is s.length >= 1.
                           # But typically empty string breakable is True if we consider 0 words. 
                           # Let's check leetcode constraints usually non-empty s. 
                           # If s is empty, loop won't run, return default dp[0]=True.
        ("a", ["b"], False)
    ]
    
    passed_count = 0
    for i, (s, wordDict, expected) in enumerate(test_cases):
        if run_test(i + 1, s, wordDict, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
