from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pass

if __name__ == '__main__':
    def run_test(i, nums, target, expected):
        sol = Solution()
        result = sol.twoSum(nums, target)
        if result:
            result.sort()
        if expected:
            expected.sort()
            
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = nums:{nums}, target:{target} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),
        ([1, 5, 9], 10, [1, 2])
    ]
    
    passed_count = 0
    for i, (nums, target, expected) in enumerate(test_cases):
        if run_test(i + 1, nums, target, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")

