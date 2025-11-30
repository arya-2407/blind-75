from typing import List

class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        pass

if __name__ == '__main__':
    def run_test(i, intervals, newInterval, expected):
        sol = Solution()
        result = sol.insert(intervals, newInterval)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = intervals:{intervals}, newInterval:{newInterval} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([[1,3], [6,9]], [2,5], [[1,5], [6,9]]),
        ([[1,2], [3,5], [6,7], [8,10], [12,16]], [4,8], [[1,2], [3,10], [12,16]]),
        ([], [5,7], [[5,7]]),
        ([[1,5]], [2,3], [[1,5]]),
        ([[1,5]], [2,7], [[1,7]]),
        ([[1,5]], [6,8], [[1,5], [6,8]]),
        ([[1,5]], [0,0], [[0,0], [1,5]])
    ]
    
    passed_count = 0
    for i, (intervals, newInterval, expected) in enumerate(test_cases):
        # Create a copy of intervals for testing in case modification happens
        intervals_copy = [x[:] for x in intervals]
        newInterval_copy = newInterval[:]
        if run_test(i + 1, intervals_copy, newInterval_copy, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
