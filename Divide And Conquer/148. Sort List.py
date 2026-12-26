"""
148. Sort List (Merge Sort on a Singly-Linked List / Divide & Conquer)

--- The Core Intuition ---
1. Why Merge Sort?: Arrays favor Quicksort or Heapsort, but singly-linked lists
   lack O(1) random access and shift nodes easily by pointer re-linking. Merge Sort
   gives us guaranteed O(N log N) time without needing an auxiliary array of values.
2. Splitting with Slow/Fast Pointers (`getMid`): Starting `slow = head` and
   `fast = head.next` finds the end of the *first* half (left-biased midpoint).
   That makes detaching the two halves clean: save `temp = right.next`, sever the
   link with `right.next = None`, and set `right = temp`.
3. Recursive Sorting + Pointer Merging: Base cases are `None` or a single node
   (already sorted). After recursively sorting `left` and `right`, `merge` weaves
   them in ascending order by reusing existing `ListNode` pointers behind a `dummy`
   sentinel.
4. No Extra Node Allocations: `merge` only rewires `.next` pointers, keeping the
   sorted list in place with respect to node objects.

--- Visual Traversal Walkthrough ---

Example: head = 4 -> 2 -> 1 -> 3

[ SPLIT 1 ]
- getMid(4 -> 2 -> 1 -> 3): slow stops at 2.
- Sever after 2:
  - left  = 4 -> 2
  - right = 1 -> 3

[ RECURSE LEFT: 4 -> 2 ]
- getMid: slow at 4 -> split into [4] and [2].
- merge([4], [2]) -> 2 -> 4.

[ RECURSE RIGHT: 1 -> 3 ]
- getMid: slow at 1 -> split into [1] and [3].
- merge([1], [3]) -> 1 -> 3.

[ MERGE AT ROOT ]
- Compare 2 vs 1 -> dummy -> 1
- Compare 2 vs 3 -> dummy -> 1 -> 2
- Compare 4 vs 3 -> dummy -> 1 -> 2 -> 3
- Attach remainder 4 -> 1 -> 2 -> 3 -> 4.

--- Complexity ---
- Time Complexity: O(N log N), where N is the number of nodes. Each recursion
  level splits the list in half (log N levels) and merges all N nodes in O(N).
- Space Complexity: O(log N) auxiliary space for the recursion call stack.
  (Note: Follow-up bottom-up iterative merge sort achieves O(1) stack space.)
"""

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        # Base Case: Empty list or single node is already sorted
        if not head or not head.next:
            return head
        
        # Locate the tail of the left half and sever the list into two halves
        left = head
        right = self.getMid(head)
        temp = right.next
        right.next = None
        right = temp

        # Recursively sort both halves, then merge them in sorted order
        left = self.sortList(left)
        right = self.sortList(right)
        return self.merge(left, right)
    
    def getMid(self, head: ListNode) -> ListNode:
        # Offset `fast` by one so `slow` lands on the last node of the left half
        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow

    def merge(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # Dummy head avoids special-casing the first merged node
        tail = dummy = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        # Attach whichever list still has remaining nodes
        if list1:
            tail.next = list1
        if list2:
            tail.next = list2

        return dummy.next
