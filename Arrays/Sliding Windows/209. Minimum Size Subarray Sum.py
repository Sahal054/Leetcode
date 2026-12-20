"""
209. Minimum Size Subarray Sum (Sliding Window / Two Pointers)

--- The Core Intuition ---
1. Contiguous Subarray + Positive Numbers: Because all elements in `nums` are
   positive integers, expanding the window (`r += 1`) strictly increases the sum,
   and shrinking the window from the left (`l += 1`) strictly decreases the sum.
   That monotonicity is what makes a sliding window valid here (unlike arrays with
   negative numbers, where shrinking could still leave a valid sum).
2. Expand-Then-Contract Window: We advance `r` one step at a time to accumulate
   `total`. As soon as `total >= target`, the current window `[l, r]` is valid,
   so we record its length `r - l + 1` and try to tighten it from the left.
3. Greedy Shrinking (`while total >= target`): Keeping `r` fixed, we peel off
   `nums[l]` and advance `l` as long as the window still meets `target`. Every
   valid contraction checks for a smaller length.
4. Unreachable Sentinel (`float('inf')`): Initializing `res` to infinity lets us
   use `min()` cleanly without special-casing the first match. If no subarray ever
   reaches `target`, `res` stays `inf` and we return `0`.

--- Visual Traversal Walkthrough ---

Example: target = 7, nums = [2, 3, 1, 2, 4, 3]
Initial: l = 0, total = 0, res = inf

[ r = 0 | nums[0] = 2 ]
- total = 2 (< 7). Window [2], no shrink.

[ r = 1 | nums[1] = 3 ]
- total = 5 (< 7). Window [2, 3], no shrink.

[ r = 2 | nums[2] = 1 ]
- total = 6 (< 7). Window [2, 3, 1], no shrink.

[ r = 3 | nums[3] = 2 ]
- total = 8 (>= 7). Valid window [2, 3, 1, 2], length = 4 -> res = 4.
- Shrink: total -= 2 -> 6, l = 1. Loop ends.

[ r = 4 | nums[4] = 4 ]
- total = 6 + 4 = 10 (>= 7).
  - Window [3, 1, 2, 4], len = 4 -> res = min(4, 4) = 4. total -= 3 -> 7, l = 2.
  - Window [1, 2, 4],    len = 3 -> res = min(3, 4) = 3. total -= 1 -> 6, l = 3.

[ r = 5 | nums[5] = 3 ]
- total = 6 + 3 = 9 (>= 7).
  - Window [2, 4, 3], len = 3 -> res = min(3, 3) = 3. total -= 2 -> 7, l = 4.
  - Window [4, 3],    len = 2 -> res = min(2, 3) = 2. total -= 4 -> 3, l = 5.

[ END ]
- Return res = 2 (subarray [4, 3]).

--- Complexity ---
- Time Complexity: O(N) where N is len(nums). Even though there is a `while`
  loop inside the `for` loop, `r` advances at most N times and `l` advances at
  most N times across the entire run, so each element is added and removed once.
- Space Complexity: O(1) auxiliary space. Only scalar variables (`l`, `r`,
  `total`, `res`) are maintained.
"""

class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        # Left edge of the sliding window and running sum of [l, r]
        l, total = 0, 0
        res = float('inf')

        # Expand the right edge of the window
        for r in range(len(nums)):
            total += nums[r]

            # Contract from the left while the window still satisfies the target
            while total >= target:
                res = min(r - l + 1, res)
                total -= nums[l]
                l += 1

        # Return 0 if no subarray ever reached `target`
        return 0 if res == float('inf') else res
