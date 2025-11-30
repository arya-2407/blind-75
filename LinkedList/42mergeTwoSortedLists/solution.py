from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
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

    def run_test(i, l1, l2, expected):
        sol = Solution()
        head1 = to_linked_list(l1)
        head2 = to_linked_list(l2)
        result_head = sol.mergeTwoLists(head1, head2)
        result = from_linked_list(result_head)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: l1={l1}, l2={l2} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
        ([1], [], [1]),
        ([2], [1], [1, 2])
    ]
    
    passed_count = 0
    for i, (l1, l2, expected) in enumerate(test_cases):
        if run_test(i + 1, l1, l2, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
