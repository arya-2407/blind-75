class Solution:
    def reverseBits(self, n: int) -> int:
        pass

if __name__ == '__main__':
    def run_test(i, n, expected):
        sol = Solution()
        result = sol.reverseBits(n)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {n} ({bin(n)}) : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    # 43261596 = 00000010100101000001111010011100
    # 964176192 = 00111001011110000010100101000000
    test_cases = [
        (43261596, 964176192),
        (0, 0),
        (4294967295, 4294967295) # All 1s
    ]
    
    passed_count = 0
    for i, (n, expected) in enumerate(test_cases):
        if run_test(i + 1, n, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
