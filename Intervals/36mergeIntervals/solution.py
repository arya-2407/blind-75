from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        pass

if __name__ == '__main__':
    def run_test(i, intervals, expected):
        sol = Solution()
        result = sol.merge(intervals)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {intervals} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([[1,3],[2,6],[8,10],[15,18]], [[1,6],[8,10],[15,18]]),
        ([[1,4],[4,5]], [[1,5]]),
        ([[1,4],[0,4]], [[0,4]]),
        ([[1,4],[0,0]], [[0,0],[1,4]]), # 0,0 is disjoint and comes before
        ([[1,4],[2,3]], [[1,4]]), # fully contained
        ([], []),
        ([[1,4]], [[1,4]])
    ]
    
    passed_count = 0
    for i, (intervals, expected) in enumerate(test_cases):
        intervals_copy = [x[:] for x in intervals]
        if run_test(i + 1, intervals_copy, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
