"""
108. Convert Sorted Array to Binary Search Tree (Divide & Conquer / Recursion)

--- The Core Intuition ---
1. BST Invariant + Balance: In a Binary Search Tree (BST), every node in the left
   subtree is strictly smaller than the root, and every node in the right subtree is
   strictly larger. Because `nums` is already sorted in ascending order, picking the
   middle element `nums[m]` as the root naturally splits the remaining elements into
   a smaller left half (`[l, m - 1]`) and a larger right half (`[m + 1, r]`).
2. Height-Balanced Guarantee: Always choosing the midpoint balances the counts of
   nodes on both sides at every level, ensuring the tree stays height-balanced (the
   depths of the two subtrees of every node never differ by more than 1). Note that
   the resulting BST is not necessarily unique—using `(l + r + 1) // 2` (upper mid)
   is equally valid.
3. Empty Range Base Case (`l > r`): When the slice `[l, r]` has no elements left,
   there is no node to construct, so we return `None`.
4. Overflow Note: In Python, integers have arbitrary precision, so `(l + r) // 2`
   is safe. In fixed-width languages (like Java/C++), `l + (r - l) // 2` prevents
   overflow.

--- Visual Traversal Walkthrough ---

Example: nums = [-10, -3, 0, 5, 9] (indices 0..4)

[ CALL (l=0, r=4) ]
- m = (0 + 4) // 2 = 2 -> root = TreeNode(0)
- Left child:  recursive(0, 1)
- Right child: recursive(3, 4)

[ LEFT SUBTREE: CALL (l=0, r=1) ]
- m = (0 + 1) // 2 = 0 -> node = TreeNode(-10)
- Left:  recursive(0, -1) -> None
- Right: recursive(1, 1)  -> m = 1 -> node = TreeNode(-3) (children None)
- Result for left: -10 -> right: -3

[ RIGHT SUBTREE: CALL (l=3, r=4) ]
- m = (3 + 4) // 2 = 3 -> node = TreeNode(5)
- Left:  recursive(3, 2) -> None
- Right: recursive(4, 4) -> node = TreeNode(9) (children None)
- Result for right: 5 -> right: 9

[ ASSEMBLED TREE ]
        0
       / \
    -10   5
      \     \
      -3     9

--- Complexity ---
- Time Complexity: O(N) where N is len(nums). Each element is visited once to
  allocate its `TreeNode`.
- Space Complexity: O(log N) auxiliary space for the recursion call stack in a
  height-balanced tree (excluding the O(N) output tree itself).
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def recursive(l: int, r: int) -> TreeNode | None:
            # Base Case: No elements remain in this subarray range
            if l > r:
                return None

            # Pick the middle element as the root to keep subtrees balanced
            m = (l + r) // 2
            root = TreeNode(nums[m])

            # Recursively build left (smaller) and right (larger) subtrees
            root.left = recursive(l, m - 1)
            root.right = recursive(m + 1, r)

            return root

        return recursive(0, len(nums) - 1)
