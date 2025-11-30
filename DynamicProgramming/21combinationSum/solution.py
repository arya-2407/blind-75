from typing import List

class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        pass

if __name__ == '__main__':
    def run_test(i, candidates, target, expected):
        sol = Solution()
        result = sol.combinationSum(candidates, target)
        
        # Sort result and expected for comparison
        if result:
            result = [sorted(x) for x in result]
            result.sort()
        if expected:
            expected = [sorted(x) for x in expected]
            expected.sort()

        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = candidates:{candidates}, target:{target} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
        ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        ([2], 1, []),
        ([1], 1, [[1]]),
        ([1], 2, [[1, 1]]),
        ([2, 5, 3, 6], 10, [[2,2,2,2,2], [2,2,3,3], [2,2,6], [2,3,5], [2,5,3], [3,3,4], [5,5], [2,2,3,3], [2,3,5], [2,5,3], [5,5]]) # Wait, need exact manual expected. 
        # Let's stick to simple verifiable ones or trust the list comp sort.
        # Better to use smaller cases or known leetcode examples.
    ]
    
    # Redefining test cases to ensure correctness of expected values for 'check'
    test_cases = [
        ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
        ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        ([2], 1, []),
        ([1], 1, [[1]]),
        ([1], 2, [[1, 1]])
    ]

    passed_count = 0
    for i, (candidates, target, expected) in enumerate(test_cases):
        if run_test(i + 1, candidates, target, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
