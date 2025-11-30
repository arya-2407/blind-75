from typing import List

class Solution:
    def rob(self, nums: List[int]) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, nums, expected):
        sol = Solution()
        result = sol.rob(nums)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {nums} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([2, 3, 2], 3), # Cannot rob 2 and 2 (circular)
        ([1, 2, 3, 1], 4),
        ([1, 2, 3], 3),
        ([1], 1),
        ([0], 0)
    ]
    
    passed_count = 0
    for i, (nums, expected) in enumerate(test_cases):
        if run_test(i + 1, nums, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
