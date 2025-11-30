from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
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

    def run_test(i, input_list, n, expected):
        sol = Solution()
        head = to_linked_list(input_list)
        result_head = sol.removeNthFromEnd(head, n)
        result = from_linked_list(result_head)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input={input_list}, n={n} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
        ([1], 1, []),
        ([1, 2], 1, [1]),
        ([1, 2], 2, [2])
    ]
    
    passed_count = 0
    for i, (input_list, n, expected) in enumerate(test_cases):
        if run_test(i + 1, input_list, n, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
