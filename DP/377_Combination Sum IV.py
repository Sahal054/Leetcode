"""
377. Combination Sum IV (Top-Down Dynamic Programming / Memoization)

--- The Core Intuition ---
1. Permutations vs. Combinations (The Name is a Trap!): Despite being called 
   "Combination Sum IV," order DOES matter here. `[1, 2]` and `[2, 1]` are counted as 
   two distinct sequences. Because any number from `nums` can appear at any position 
   again and again, our `dfs` state only needs ONE variable: `total` (the current sum 
   built so far)—no `start` pointer or index `i` needed!
2. Looping Over All `nums` Every Time: At any `total`, we try adding *every* `num` in 
   `nums` (`dfs(total + num)`). Looping over the entire `nums` array at every step 
   is what naturally generates all ordered sequences (permutations) that sum to `target`.
3. Delta Memoization (`count - before`): Instead of returning a sub-count from `dfs` 
   and adding it up, your code accumulates into a `nonlocal count` variable. To cache 
   how many valid paths can be reached *from* a given `total`, we record `before = count` 
   before exploring all children of `total`, and after the loop finishes, the exact number 
   of new target hits discovered from this `total` is `count - before`.
4. Cache Hit Accumulation (`count += memo[total]`): When `total` is already in `memo`, 
   we don't need to re-explore its subtree—we immediately add `memo[total]` to `count` 
   and return.

--- Visual Traversal Walkthrough ---

Example: nums = [1, 2], target = 3
(Valid ordered sequences summing to 3: [1,1,1], [1,2], [2,1] -> total = 3)
Initial state: memo = {}, count = 0

[ ROOT CALL: dfs(0) ]
- before = 0. Loop over nums = [1, 2]:

[ BRANCH 1: dfs(0 + 1) -> dfs(1) ]
- before = 0. Try +1 -> dfs(2), try +2 -> dfs(3):
  - dfs(2):
    - before = 0. Try +1 -> dfs(3):
      - total == 3! count becomes 1, return.
    - Try +2 -> dfs(4) (> 3, return).
    - memo[2] = 1 - 0 = 1. (From sum 2, there is 1 way to reach 3: [+1])
  - Back in dfs(1), try +2 -> dfs(3):
    - total == 3! count becomes 2, return.
- memo[1] = 2 - 0 = 2. (From sum 1, there are 2 ways to reach 3: [+1,+1] and [+2])

[ BRANCH 2: dfs(0 + 2) -> dfs(2) ]
- CACHE HIT! total = 2 is in memo with value 1.
- count += memo[2] -> count becomes 2 + 1 = 3. Return immediately!

[ END OF dfs(0) ]
- memo[0] = 3 - 0 = 3.
- Return count = 3.

--- Complexity ---
- Time Complexity: $O(T \times N)$ where $T$ is `target` and $N$ is `len(nums)`. 
  There are at most $T + 1$ unique states (`total` from `0` to `target`), and for each 
  uncached state we loop through all $N$ numbers in `nums` in $O(1)$ work per step.
- Space Complexity: $O(T)$ for the `memo` dictionary (at most $T + 1$ entries) plus 
  $O(T)$ for the maximum depth of the recursive call stack (e.g., adding `1` repeatedly 
  up to `target`).
"""

class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        # Maps `total` -> number of valid ways to reach `target` starting from `total`
        memo = {}
        count = 0

        def dfs(total):
            nonlocal count

            # Base Case 1: Reached exact target; record 1 valid sequence
            if total == target:
                count += 1
                return 
            
            # Base Case 2: Overshot target (assumes positive numbers in nums)
            if total > target:
                return
            
            # CACHE CHECK: Add all ways from this `total` directly into `count`
            if total in memo:
                count += memo[total]
                return 
            
            # Snapshot `count` before exploring choices from this `total`
            before = count

            # Try every candidate at every step (allows duplicates and different orders)
            for num in nums:
                dfs(total + num)
                
            # Store the net number of target completions contributed by this `total`
            memo[total] = count - before

        # Start from running sum 0
        dfs(0)
        return count
