from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        pass

if __name__ == '__main__':
    def run_test(i, nums, expected):
        sol = Solution()
        result = sol.threeSum(nums)
        
        # Sort result and expected for comparison
        if result:
            result = [sorted(x) for x in result]
            result.sort()
        if expected:
            expected = [sorted(x) for x in expected]
            expected.sort()

        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {nums} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
        ([], []),
        ([0], []),
        ([0, 0, 0], [[0, 0, 0]]),
        ([0, 0, 0, 0], [[0, 0, 0]]),
        ([-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]])
    ]
    
    passed_count = 0
    for i, (nums, expected) in enumerate(test_cases):
        if run_test(i + 1, nums, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")

