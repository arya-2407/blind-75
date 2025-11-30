from typing import List

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        pass

if __name__ == '__main__':
    def run_test(i, nums, expected):
        sol = Solution()
        result = sol.canJump(nums)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {nums} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([2, 3, 1, 1, 4], True),
        ([3, 2, 1, 0, 4], False),
        ([0], True),
        ([1], True),
        ([2, 0, 0], True),
        ([1, 2, 3], True),
        ([0, 2, 3], False) # Stuck at start
    ]
    
    passed_count = 0
    for i, (nums, expected) in enumerate(test_cases):
        if run_test(i + 1, nums, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
