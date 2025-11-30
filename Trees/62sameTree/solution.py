from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pass

if __name__ == '__main__':
    def build_tree(nodes):
        if not nodes:
            return None
        root = TreeNode(nodes[0])
        queue = [root]
        i = 1
        while i < len(nodes):
            curr = queue.pop(0)
            if i < len(nodes) and nodes[i] is not None:
                curr.left = TreeNode(nodes[i])
                queue.append(curr.left)
            i += 1
            if i < len(nodes) and nodes[i] is not None:
                curr.right = TreeNode(nodes[i])
                queue.append(curr.right)
            i += 1
        return root

    def run_test(i, p_nodes, q_nodes, expected):
        sol = Solution()
        p = build_tree(p_nodes)
        q = build_tree(q_nodes)
        result = sol.isSameTree(p, q)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: p={p_nodes}, q={q_nodes} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([1, 2, 3], [1, 2, 3], True),
        ([1, 2], [1, None, 2], False),
        ([1, 2, 1], [1, 1, 2], False),
        ([], [], True),
        ([], [0], False)
    ]
    
    passed_count = 0
    for i, (p_nodes, q_nodes, expected) in enumerate(test_cases):
        if run_test(i + 1, p_nodes, q_nodes, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
