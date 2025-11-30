from typing import List

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        pass

if __name__ == '__main__':
    def run_test(i, nums, expected):
        sol = Solution()
        result = sol.containsDuplicate(nums)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {nums} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([1, 2, 3, 1], True),
        ([1, 2, 3, 4], False),
        ([1, 1, 1, 3, 3, 4, 3, 2, 4, 2], True),
        ([], False),
        ([1], False)
    ]
    
    passed_count = 0
    for i, (nums, expected) in enumerate(test_cases):
        if run_test(i + 1, nums, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")

