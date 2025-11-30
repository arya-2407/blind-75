from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, prices, expected):
        sol = Solution()
        result = sol.maxProfit(prices)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {prices} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2], 1),
        ([2, 4, 1], 2),
        ([2, 1, 2, 1, 0, 1, 2], 2)
    ]
    
    passed_count = 0
    for i, (prices, expected) in enumerate(test_cases):
        if run_test(i + 1, prices, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")

