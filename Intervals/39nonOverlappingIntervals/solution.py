from typing import List

class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, intervals, expected):
        sol = Solution()
        result = sol.eraseOverlapIntervals(intervals)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {intervals} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([[1,2],[2,3],[3,4],[1,3]], 1), # [1,3] can be removed
        ([[1,2],[1,2],[1,2]], 2),
        ([[1,2],[2,3]], 0),
        ([[1,100],[11,22],[1,11],[2,12]], 2) # remove [1,100] and [2,12] -> keep [1,11], [11,22]
    ]
    
    passed_count = 0
    for i, (intervals, expected) in enumerate(test_cases):
        intervals_copy = [x[:] for x in intervals]
        if run_test(i + 1, intervals_copy, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
