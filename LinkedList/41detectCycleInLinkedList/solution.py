from typing import Optional

class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        pass

if __name__ == '__main__':
    # Helper to create cycle
    def create_cycle_list(lst, pos):
        if not lst:
            return None
        head = ListNode(lst[0])
        curr = head
        nodes = [head]
        for val in lst[1:]:
            curr.next = ListNode(val)
            curr = curr.next
            nodes.append(curr)
        
        if pos != -1:
            curr.next = nodes[pos]
        return head

    def run_test(i, input_list, pos, expected):
        sol = Solution()
        head = create_cycle_list(input_list, pos)
        result = sol.hasCycle(head)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {input_list}, pos={pos} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([3, 2, 0, -4], 1, True), # Cycle loops back to index 1 (val 2)
        ([1, 2], 0, True),        # Cycle loops back to index 0 (val 1)
        ([1], -1, False),         # No cycle
        ([], -1, False),          # Empty list
        ([1, 2, 3], -1, False)
    ]
    
    passed_count = 0
    for i, (input_list, pos, expected) in enumerate(test_cases):
        if run_test(i + 1, input_list, pos, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
