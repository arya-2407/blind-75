from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        pass

if __name__ == '__main__':
    def to_linked_list(lst):
        if not lst:
            return None
        head = ListNode(lst[0])
        curr = head
        for val in lst[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        return head

    def from_linked_list(node):
        res = []
        while node:
            res.append(node.val)
            node = node.next
        return res

    def run_test(i, input_list, expected):
        sol = Solution()
        head = to_linked_list(input_list)
        sol.reorderList(head)
        result = from_linked_list(head)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input={input_list} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([1, 2, 3, 4], [1, 4, 2, 3]),
        ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]),
        ([], []),
        ([1], [1]),
        ([1, 2], [1, 2])
    ]
    
    passed_count = 0
    for i, (input_list, expected) in enumerate(test_cases):
        if run_test(i + 1, input_list, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
