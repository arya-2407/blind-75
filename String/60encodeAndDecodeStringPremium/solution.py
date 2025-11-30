from typing import List

class Solution:
    def encode(self, strs: List[str]) -> str:
        """Encodes a list of strings to a single string."""
        pass

    def decode(self, s: str) -> List[str]:
        """Decodes a single string to a list of strings."""
        pass

if __name__ == '__main__':
    def run_test(i, strs):
        sol = Solution()
        encoded = sol.encode(strs)
        decoded = sol.decode(encoded)
        
        status = "✅" if decoded == strs else "❌"
        print(f"Test {i}: input = {strs} : {status}")
        
        if decoded != strs:
            print(f"Got:\n{decoded}\nExpected:\n{strs}")
            print(f"Encoded was: {encoded}")
        print("==========================")
        return decoded == strs

    # Test Cases
    test_cases = [
        ["lint", "code", "love", "you"],
        ["we", "say", ":", "yes"],
        [""],
        [],
        ["a", "b", "c"],
        ["#", "##", "###"], # Delimiter characters in content
        ["longstringwithno spaces", "another one"]
    ]
    
    passed_count = 0
    for i, strs in enumerate(test_cases):
        if run_test(i + 1, strs):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
