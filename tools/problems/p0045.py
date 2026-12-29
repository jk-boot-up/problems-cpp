"""45. Jump Game II"""

PROBLEM = dict(
    num=45,
    slug='jump-game-ii',
    title='Jump Game II',
    diff='Medium',
    topic='Array / String',
    spec=r"""
You start at index `0` of `nums`; `nums[i]` is the maximum jump length from `i`. The last index is always reachable.
Return the **minimum number of jumps** needed to reach the last index.

**Example 1**
```
Input:  nums = [2,3,1,1,4]
Output: 2   (0 → 1 → 4)
```

**Example 2**
```
Input:  nums = [2,3,0,1,4]
Output: 2
```

**Constraints**
* `1 <= nums.length <= 10^4`
* `0 <= nums[i] <= 1000`
* The last index is reachable.
""",
    test=r"""
static JumpGameII solution;

TEST(example1) { expectEqual(2, solution.jump({2, 3, 1, 1, 4})); }

TEST(example2) { expectEqual(2, solution.jump({2, 3, 0, 1, 4})); }

TEST(alreadyThere) { expectEqual(0, solution.jump({0})); }

TEST(oneStepEachTime) { expectEqual(3, solution.jump({1, 1, 1, 1})); }
""",
    versions=[
        dict(
            name='Dynamic programming',
            idea='jumps[i] = fewest jumps to reach i; relax every index reachable from i.',
            approach=r"""
**DP over positions.** `dp[0] = 0`, every other entry starts at infinity. For each `i`, for each `j` in `i+1 … i+nums[i]`,
set `dp[j] = min(dp[j], dp[i] + 1)`.

* Time: **O(n²)** — each index may relax up to n later indices.
* Space: **O(n)** — the dp array.
""",
            code=r"""
class JumpGameII {
public:
    int jump(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<int> dp(n, INT_MAX);
        dp[0] = 0;
        for (int i = 0; i < n; ++i) {
            for (int j = i + 1; j <= std::min(n - 1, i + nums[i]); ++j) {
                dp[j] = std::min(dp[j], dp[i] + 1);
            }
        }
        return dp[n - 1];
    }
};
""",
            trace=r"""
function run(a) {
  const n = a.length, dp = new Array(n).fill('∞');
  dp[0] = 0;
  A.step('dp[i] is the fewest jumps needed to reach index i. Index 0 needs none.', A.arr('nums', a), A.arr('dp', dp, { hl: { 0: 'ok' } }));
  for (let i = 0; i < n; i++) {
    const upd = [];
    for (let j = i + 1; j <= Math.min(n - 1, i + a[i]); j++) if (dp[j] === '∞' || dp[i] + 1 < dp[j]) { dp[j] = dp[i] + 1; upd.push([j, 'ok']); }
    if (i + a[i] > i) A.step(`From index ${i} (${dp[i]} jumps) we reach indices ${i + 1} to ${Math.min(n - 1, i + a[i])} in ${dp[i] + 1} jumps.${upd.length ? '' : ' Nothing improves.'}`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('dp', dp, { hl: upd.concat([[i, 'cur']]) }));
  }
  A.step(`dp[${n - 1}] = ${dp[n - 1]}.`, A.arr('dp', dp, { hl: { [n - 1]: 'ok' } }), A.text('Result', dp[n - 1], 'ok'));
}
A.scenario('Two jumps', 'nums = [2,3,1,1,4]', () => run([2, 3, 1, 1, 4]));
""",
        ),
        dict(
            name='Greedy windows',
            idea='Breadth-first in disguise: each jump covers a window of indices; the next window ends at the farthest reach from it.',
            approach=r"""
**Greedy levels.** All indices reachable with `j` jumps form a window ending at `end`. While scanning that window, track
`farthest = max(i + nums[i])`. When `i` reaches `end`, we must take another jump: `jumps++`, `end = farthest`.

* Time: **O(n)** — every index is scanned once across all windows.
* Space: **O(1)** — three counters.
""",
            code=r"""
class JumpGameII {
public:
    int jump(const std::vector<int>& nums) {
        int jumps = 0, end = 0, farthest = 0;
        for (int i = 0; i < std::ssize(nums) - 1; ++i) {
            farthest = std::max(farthest, i + nums[i]);
            if (i == end) {
                ++jumps;
                end = farthest;
            }
        }
        return jumps;
    }
};
""",
            trace=r"""
function run(a) {
  let jumps = 0, end = 0, far = 0, start = 0;
  A.step('Think in levels: the indices reachable with the same number of jumps form a window. The first window holds only index 0.', A.arr('nums', a, { range: [0, 0] }), A.vars({ jumps, end, farthest: far }));
  for (let i = 0; i < a.length - 1; i++) {
    far = Math.max(far, i + a[i]);
    A.step(`Index ${i} can reach index ${i + a[i]}. The farthest reach from this window is ${far}.`, A.arr('nums', a, { range: [start, end], ptr: [[i, 'i']], hl: { [i]: 'cur', [Math.min(far, a.length - 1)]: 'alt' } }), A.vars({ jumps, end, farthest: far }));
    if (i === end) {
      jumps++; start = end + 1; end = far;
      A.step(`We reached the end of the window, so one more jump is needed. Jumps = ${jumps}; the next window is ${start} to ${Math.min(end, a.length - 1)}.`, A.arr('nums', a, { range: [start, Math.min(end, a.length - 1)] }), A.vars({ jumps, end, farthest: far }));
    }
  }
  A.step(`The last index is inside the current window. The minimum number of jumps is ${jumps}.`, A.arr('nums', a, { hl: { [a.length - 1]: 'ok' } }), A.text('Result', jumps, 'ok'));
}
A.scenario('Two jumps', 'nums = [2,3,1,1,4]', () => run([2, 3, 1, 1, 4]));
A.scenario('One step at a time', 'nums = [1,1,1,1]', () => run([1, 1, 1, 1]));
A.scenario('Edge: already at the end', 'nums = [0]', () => run([0]));
""",
        ),
    ],
)
