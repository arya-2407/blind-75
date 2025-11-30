from typing import List

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        pass

if __name__ == '__main__':
    def run_test(i, board, word, expected):
        sol = Solution()
        # Deep copy board as backtracking might modify it temporarily (though should restore)
        board_copy = [row[:] for row in board]
        result = sol.exist(board_copy, word)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: word = {word} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    board1 = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    test_cases = [
        (board1, "ABCCED", True),
        (board1, "SEE", True),
        (board1, "ABCB", False),
        ([["a"]], "a", True),
        ([["a"]], "b", False)
    ]
    
    passed_count = 0
    for i, (board, word, expected) in enumerate(test_cases):
        if run_test(i + 1, board, word, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
