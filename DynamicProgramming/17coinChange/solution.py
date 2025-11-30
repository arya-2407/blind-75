from typing import List

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, coins, amount, expected):
        sol = Solution()
        result = sol.coinChange(coins, amount)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = coins:{coins}, amount:{amount} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
        ([1, 3, 4, 5], 7, 2),
        ([2, 5, 3, 6], 10, 2),
        ([1], 1, 1),
        ([1], 2, 2)
    ]
    
    passed_count = 0
    for i, (coins, amount, expected) in enumerate(test_cases):
        if run_test(i + 1, coins, amount, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
