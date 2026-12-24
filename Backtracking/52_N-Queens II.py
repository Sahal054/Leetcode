"""
52. N-Queens II (Backtracking / Constraint Propagation with Sets)

--- The Core Intuition ---
1. One Queen Per Row: On an `n x n` chessboard, each row `r` must contain exactly
   one queen. That eliminates the need to track `(r, c)` pairs for placement—we
   simply recurse row by row (`backtrack(r + 1)`) and pick a column `c` in `range(n)`.
2. O(1) Attack Detection via Coordinate Invariants: Instead of scanning the board
   to check if `(r, c)` is under attack, we track three sets of "threatened lines":
   - Columns: `c in cols`
   - Main / Negative diagonals (top-left to bottom-right): `(r - c) in negDiag`
     Every cell along the same `\` diagonal shares the exact same `r - c` difference.
   - Anti / Positive diagonals (top-right to bottom-left): `(r + c) in posDiag`
     Every cell along the same `/` diagonal shares the exact same `r + c` sum.
3. Pruning + Backtracking: If any of the three sets already contains the current
   line, we `continue`. Otherwise, we place the queen (add to all three sets),
   recurse to `r + 1`, and remove all three keys on the way back so sibling
   branches can reuse those squares.
4. Counting Only: Unlike N-Queens I (LeetCode 51), we do not need to materialize
   board strings—hitting `r == n` simply increments `self.count` by 1.

--- Visual Traversal Walkthrough ---

Example: n = 4 (Target: 2 valid configurations)
Initial: cols = set(), negDiag = set(), posDiag = set(), count = 0

[ ROW 0 ]
- c = 0: place Q at (0,0). cols={0}, neg={0}, pos={0}.
  - Row 1: c=0,1 blocked; c=2 ok -> (1,2). cols={0,2}, neg={0,-1}, pos={0,3}.
    - Row 2: c=0,1,2,3 all blocked (c=0 in cols, c=1 in neg, c=2 in cols, c=3 in pos). Dead end!
    - Backtrack (1,2), backtrack (0,0).
- c = 1: place Q at (0,1). cols={1}, neg={-1}, pos={1}.
  - Row 1: c=3 ok -> (1,3). cols={1,3}, neg={-1,-2}, pos={1,4}.
    - Row 2: c=0 ok -> (2,0). cols={0,1,3}, neg={-1,-2,2}, pos={1,2,4}.
      - Row 3: c=2 ok -> (3,2). r == 4 -> self.count = 1!
      - Backtrack (2,0).
    - Backtrack (1,3).
  - Backtrack (0,1).
- c = 2: place Q at (0,2) -> leads to second valid solution: (0,2), (1,0), (2,3), (3,1).
  - self.count = 2.
- c = 3: symmetric to c = 0, no extra solutions.

[ END ]
- Return self.count = 2.

--- Complexity ---
- Time Complexity: O(N!) upper bound (more tightly bounded in practice by pruning,
  roughly O(N!) / sub-exponential growth with N). Each row branches at most N ways,
  and each constraint check/update is O(1).
- Space Complexity: O(N) auxiliary space. The three sets each hold at most N
  entries along the active path, and the recursion stack reaches depth N.
"""

class Solution:
    def totalNQueens(self, n: int) -> int:
        # Total valid board configurations found
        self.count = 0

        # Active threat lines occupied by queens in rows 0 .. r-1
        cols = set()
        negDiag = set()  # r - c (top-left to bottom-right)
        posDiag = set()  # r + c (bottom-left to top-right)

        def backtrack(r):
            # Base Case: Placed one non-attacking queen in every row 0 .. n-1
            if r == n:
                self.count += 1
                return

            for c in range(n):
                # Skip any column or diagonal already under attack
                if c in cols or (r - c) in negDiag or (r + c) in posDiag:
                    continue

                # 1. PLACE QUEEN (record constraints)
                cols.add(c)
                negDiag.add(r - c)
                posDiag.add(r + c)

                # 2. EXPLORE NEXT ROW
                backtrack(r + 1)

                # 3. REMOVE QUEEN (undo constraints for sibling branches)
                cols.remove(c)
                negDiag.remove(r - c)
                posDiag.remove(r + c)

        backtrack(0)
        return self.count
