"""
79. Word Search (Backtracking / Grid DFS)

--- The Core Intuition ---
1. Grid DFS + Backtracking (Why `visit.remove` is Required): Unlike "Number of Islands"
   (where once a land cell is visited, you never need it again), in Word Search, a cell
   visited along one unsuccessful path might be needed along a *different* path later.
   Therefore, we add `(r, c)` to `visit` before exploring its 4 neighbors, and we
   MUST `visit.remove((r, c))` when backtracking so other branches can reuse that cell.
   (A single word path still cannot reuse the same cell twice, which `(r, c) in visit`
   prevents).
2. Index `i` Tracks Progress Along `word`: `i` represents the index of the character in
   `word` we are currently trying to match at cell `(r, c)`. When `i == len(word)`, we
   have matched every single character in `word` and immediately return `True`.
3. Short-Circuiting with `or`: Exploring all 4 directions (`down`, `up`, `right`, `left`)
   with `or` means the moment *any* neighbor path succeeds (`True`), Python short-circuits
   and bubbles `True` all the way back up.
4. Multiple Starting Points: Any cell on the board could be the first letter (`word[0]`),
   so the outer nested loop launches `backtrack(r, c, 0)` from every coordinate `(r, c)`
   until one returns `True`.

--- Visual Traversal Walkthrough ---

Example:
board = [
  ["A", "B", "C", "E"],
  ["S", "F", "C", "S"],
  ["A", "D", "E", "E"]
]
word = "ABCCED"

[ START AT (0, 0) -> 'A', i = 0 ]
- Matches word[0] ('A'). visit.add((0, 0)).
- Explore neighbors for i = 1 ('B'):
  - (1, 0) is 'S' != 'B' -> False.
  - (0, 1) is 'B' == 'B' -> True!

[ AT (0, 1) -> 'B', i = 1 ]
- visit.add((0, 1)). visit = {(0,0), (0,1)}.
- Explore neighbors for i = 2 ('C'):
  - (0, 2) is 'C' == 'C' -> True!

[ AT (0, 2) -> 'C', i = 2 ]
- visit.add((0, 2)). visit = {(0,0), (0,1), (0,2)}.
- Explore neighbors for i = 3 ('C'):
  - (1, 2) is 'C' == 'C' -> True!

[ AT (1, 2) -> 'C', i = 3 ]
- visit.add((1, 2)).
- Explore neighbors for i = 4 ('E'):
  - (2, 2) is 'E' == 'E' -> True!

[ AT (2, 2) -> 'E', i = 4 ]
- visit.add((2, 2)).
- Explore neighbors for i = 5 ('D'):
  - (2, 1) is 'D' == 'D' -> True!

[ AT (2, 1) -> 'D', i = 5 ]
- visit.add((2, 1)).
- Next call is backtrack(..., i = 6):
  - i == len(word) (6 == 6) -> BASE CASE HIT! Returns True.
- All `or` chains unwind returning True -> outer loop returns True!

(If a branch fails, `visit.remove((r, c))` runs before returning False so the cell
stays available for other starting positions or paths.)

--- Complexity ---
- Time Complexity: $O(M \times N \times 4^L)$ where $M$ is `ROWS`, $N$ is `COLS`, and $L$
  is `len(word)`. There are $M \times N$ starting cells, and from each cell the path
  can branch in up to 4 directions up to depth $L$ (in practice slightly less than $4^L$
  because we never step immediately backward onto the cell we just came from, giving
  roughly $3^L$ after the first step).
- Space Complexity: $O(L)$ auxiliary space. At any instant, `visit` holds at most $L$
  cells along the active path, and the recursion call stack reaches at most depth $L$.
"""

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        ROWS = len(board)
        COLS = len(board[0])
        
        # Tracks cells used in the *current* word path so a single path doesn't reuse a cell
        visit = set()

        def backtrack(r, c, i):
            # Base Case 1: Matched all characters in `word`
            if i == len(word):
                return True
            
            # Base Case 2: Out of bounds, already used on this path, or wrong character
            if (r not in range(ROWS) or 
                c not in range(COLS) or 
                (r, c) in visit or 
                board[r][c] != word[i]):
                return False

            # 1. MARK CHOICE (Lock cell for the current path)
            visit.add((r, c))

            # 2. EXPLORE 4 NEIGHBORS for the next character (i + 1)
            res = (backtrack(r + 1, c, i + 1) or
                   backtrack(r - 1, c, i + 1) or 
                   backtrack(r, c + 1, i + 1) or
                   backtrack(r, c - 1, i + 1))

            # 3. UNDO CHOICE (Release cell so other paths/starting points can use it)
            visit.remove((r, c))
            
            return res
        
        # Try starting the word from every cell on the board
        for r in range(ROWS):
            for c in range(COLS):
                if backtrack(r, c, 0):
                    return True
        
        return False
