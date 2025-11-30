class Solution:
    def hammingWeight(self, n: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, n, expected):
        sol = Solution()
        result = sol.hammingWeight(n)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {n} ({bin(n)}) : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        (11, 3), # 1011 -> 3 ones
        (128, 1), # 10000000 -> 1 one
        (0, 0),
        (4294967293, 31) # 1111...1101 (32 bits, -3 signed but unsigned check)
    ]
    
    passed_count = 0
    for i, (n, expected) in enumerate(test_cases):
        if run_test(i + 1, n, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
