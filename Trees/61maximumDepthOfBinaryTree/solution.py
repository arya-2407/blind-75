from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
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

    def run_test(i, nodes, expected):
        sol = Solution()
        root = build_tree(nodes)
        result = sol.maxDepth(root)
        
        status = "✅" if result == expected else "❌"
        print(f"Test {i}: input = {nodes} : {status}")
        
        if result != expected:
            print(f"Got:\n{result}\nExpected:\n{expected}")
        print("==========================")
        return result == expected

    # Test Cases
    test_cases = [
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1, None, 2], 2),
        ([], 0),
        ([0], 1)
    ]
    
    passed_count = 0
    for i, (nodes, expected) in enumerate(test_cases):
        if run_test(i + 1, nodes, expected):
            passed_count += 1
            
    print(f"Passed {passed_count}/{len(test_cases)} tests")
