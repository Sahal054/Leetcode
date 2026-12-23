"""
2405. Optimal Partition of String (Greedy / Hash Set Reset)

--- The Core Intuition ---
1. Greedy Substring Growth: To minimize the total number of substrings, each
   substring should stay as long as possible before we are forced to cut.
2. Conflict Trigger (`ch in seen`): While scanning `s` left to right, we track
   the characters in the active substring using a set `seen`. The moment we see
   a character already in `seen`, keeping it in the current substring would
   violate the uniqueness rule.
3. Cut and Reset: We increment `count` to start a new substring, clear `seen`,
   and add `ch` as the first character of that fresh substring.
4. Starting `count = 1`: A non-empty string always forms at least one partition
   (assuming `s` is non-empty per problem constraints; if `s` could be empty,
   guard with `if not s: return 0`).

--- Visual Traversal Walkthrough ---

Example: s = "abacaba"
Initial: seen = set(), count = 1

[ ch = 'a' ]
- Not in seen -> seen = {'a'}, count = 1

[ ch = 'b' ]
- Not in seen -> seen = {'a', 'b'}, count = 1

[ ch = 'a' ]
- Already in seen! Cut here: count = 2, seen.clear(), add 'a' -> seen = {'a'}
  (Substring 1 so far: "ab")

[ ch = 'c' ]
- Not in seen -> seen = {'a', 'c'}, count = 2

[ ch = 'a' ]
- Already in seen! Cut here: count = 3, seen.clear(), add 'a' -> seen = {'a'}
  (Substring 2: "aca")

[ ch = 'b' ]
- Not in seen -> seen = {'a', 'b'}, count = 3

[ ch = 'a' ]
- Already in seen! Cut here: count = 4, seen.clear(), add 'a' -> seen = {'a'}
  (Substring 3: "ab")

[ END ]
- Substring 4: "a". Return count = 4.

--- Complexity ---
- Time Complexity: O(N) where N is len(s). Each character is checked, added,
  and (at most once) cleared from `seen` in O(1) average time.
- Space Complexity: O(Sigma) where Sigma is the alphabet size (at most 26 for
  lowercase English letters), so O(1) bounded space.
"""

class Solution:
    def partitionString(self, s: str) -> int:
        # Characters present in the current substring
        seen = set()
        # Counts partitions (1 for the initial active substring)
        count = 1

        for ch in s:
            # Duplicate forces a partition boundary before `ch`
            if ch in seen:
                count += 1
                seen.clear()
            seen.add(ch)

        return count
