from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pass

if __name__ == '__main__':
    def run_test(i, strs, expected):
        sol = Solution()
        result = sol.groupAnagrams(strs)
        
        # Sort inner lists and outer list for comparison
        # Since values can be strings, we can sort the strings within groups
        # and then sort the groups based on first element or something deterministic
        if result:
            result = [sorted(x) for x in result]
            # Sort groups by their content (converted to tuple for sorting)
            result.sort(key=lambda x: tuple(x))
            
        if expected:
            expected = [sorted(x) for x in expected]
            expected.sort(key=lambda x: tuple(x))

        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {strs} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        (["eat","tea","tan","ate","nat","bat"], [["bat"],["nat","tan"],["ate","eat","tea"]]),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["a", "b", "c"], [["a"], ["b"], ["c"]])
    ]
    
    passed_count = 0
    for i, (strs, expected) in enumerate(test_cases):
        if run_test(i + 1, strs, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
