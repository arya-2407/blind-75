from typing import List

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, nums, target, expected):
        sol = Solution()
        result = sol.search(nums, target)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = nums:{nums}, target:{target} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1),
        ([5, 1, 3], 3, 2),
        ([1, 3], 3, 1)
    ]
    
    passed_count = 0
    for i, (nums, target, expected) in enumerate(test_cases):
        if run_test(i + 1, nums, target, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")

