"""
11. Container With Most Water (Two Pointers / Greedy)

--- The Core Intuition ---
1. Maximum Width Starting Point: To maximize `width * min(height[l], height[r])`, we 
   want both a wide distance between lines and tall vertical lines. Starting with `l = 0` 
   and `r = len(height) - 1` gives us the widest possible container right away (`r - l`).
2. Bottlenecked by the Shorter Line: Water level is strictly limited by the shorter 
   of the two boundary lines (`min(height[l], height[r])`). Any taller line can hold 
   water up to the height of the shorter one before spilling over.
3. Why Move the Smaller Pointer (`l` or `r`)?: As we move the pointers inward, the 
   width `(r - l)` always shrinks by 1. The ONLY way to possibly find a larger area 
   is if the new height bottleneck increases. Moving the *taller* pointer inward can 
   never increase `min(height[l], height[r])` (the new minimum will be at most the 
   unchanged shorter line, while width is smaller). Therefore, we always advance the 
   shorter pointer in hopes of finding a taller line.
4. Equal Heights (`else: r -= 1` or `l += 1`): When `height[l] == height[r]`, moving 
   either pointer inward yields the same trade-off—shrinking width by 1 while hoping 
   the next line is taller than that shared height—so moving `r -= 1` (or `l += 1`) 
   is completely valid.

--- Visual Traversal Walkthrough ---

Example: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Initial: l = 0 (h=1), r = 8 (h=7), res = 0

[ STEP 1: l=0, r=8 ]
- width = 8 - 0 = 8, min_h = min(1, 7) = 1
- area = 8 * 1 = 8 -> res = max(8, 0) = 8
- height[0] (1) < height[8] (7) -> move left pointer: l becomes 1 (h=8).

[ STEP 2: l=1, r=8 ]
- width = 8 - 1 = 7, min_h = min(8, 7) = 7
- area = 7 * 7 = 49 -> res = max(49, 8) = 49
- height[1] (8) > height[8] (7) -> move right pointer: r becomes 7 (h=3).

[ STEP 3: l=1, r=7 ]
- width = 7 - 1 = 6, min_h = min(8, 3) = 3
- area = 6 * 3 = 18 -> res = max(18, 49) = 49
- height[1] (8) > height[7] (3) -> move right pointer: r becomes 6 (h=8).

[ STEP 4: l=1, r=6 ]
- width = 6 - 1 = 5, min_h = min(8, 8) = 8
- area = 5 * 8 = 40 -> res = max(40, 49) = 49
- height[1] (8) == height[6] (8) -> `else` branch runs: r becomes 5 (h=4).

[ REMAINING STEPS: l=1..5, r=5 ]
- Every subsequent step has width <= 4 and height <= 8, so max possible area is 32 (< 49).
- Loop stops when `l < r` becomes False (l == r).

[ RESOLUTION ]
- Return res = 49.

--- Complexity ---
- Time Complexity: $O(N)$ where $N$ is the length of `height`. The two pointers start 
  at opposite ends and move inward until they meet, inspecting each index at most once.
- Space Complexity: $O(1)$ auxiliary space. Only a few scalar variables (`res`, `area`, 
  `l`, `r`) are used.
"""

class Solution:
    def maxArea(self, height: list[int]) -> int:
        res = 0
        area = 0

        # Start with the widest possible base between the left and right edges
        l = 0
        r = len(height) - 1

        while l < r:
            # Width is distance between pointers; height is capped by the shorter wall
            area = (r - l) * min(height[l], height[r])
            res = max(area, res)

            # Advance the pointer with the smaller height to search for a taller wall
            if height[l] < height[r]:
                l += 1
            elif height[l] > height[r]:
                r -= 1
            else:
                # When both heights are equal, moving either pointer inward is valid
                r -= 1
                
        return res
