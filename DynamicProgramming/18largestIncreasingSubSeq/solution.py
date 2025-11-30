from typing import List

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, nums, expected):
        sol = Solution()
        result = sol.lengthOfLIS(nums)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {nums} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
        ([0, 1, 0, 3, 2, 3], 4),
        ([7, 7, 7, 7, 7, 7, 7], 1),
        ([4, 10, 4, 3, 8, 9], 3),
        ([1, 3, 6, 7, 9, 4, 10, 5, 6], 6),
        ([], 0)
    ]
    
    passed_count = 0
    for i, (nums, expected) in enumerate(test_cases):
        if run_test(i + 1, nums, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
