"""55. Jump Game"""

PROBLEM = dict(
    num=55,
    slug='jump-game',
    title='Jump Game',
    diff='Medium',
    topic='Array / String',
    spec=r"""
You start at index `0` of `nums`. Each `nums[i]` is the **maximum** jump length from position `i`.
Return `true` if you can reach the last index, otherwise `false`.

**Example 1**
```
Input:  nums = [2,3,1,1,4]
Output: true   (0 → 1 → 4)
```

**Example 2**
```
Input:  nums = [3,2,1,0,4]
Output: false  (every path gets stuck at index 3)
```

**Constraints**
* `1 <= nums.length <= 10^4`
* `0 <= nums[i] <= 10^5`
""",
    test=r"""
static JumpGame solution;

TEST(reachable) { expectTrue(solution.canJump({2, 3, 1, 1, 4})); }

TEST(blockedByZero) { expectFalse(solution.canJump({3, 2, 1, 0, 4})); }

TEST(singleElement) { expectTrue(solution.canJump({0})); }
""",
    versions=[
        dict(
            name='Mark all reachable places',
            idea='From each reachable index, mark every index within its jump.',
            approach=r"""
**DP forward.** Index 0 is reachable. Go from left to right; each reachable index `i` makes `i + 1 … i + nums[i]` reachable. Many places are marked several times.

* Time: **O(n²)** — up to `n` marks per index.
* Space: **O(n)** — the marks.
""",
            code=r"""
class JumpGame {
public:
    bool canJump(const std::vector<int>& nums) {
        int n = std::ssize(nums);
        std::vector<bool> reachable(n);
        reachable[0] = true;
        for (int i = 0; i < n; ++i) {
            if (!reachable[i]) continue;
            for (int j = i + 1; j < n && j <= i + nums[i]; ++j) reachable[j] = true;
        }
        return reachable[n - 1];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(a) {
  const n = a.length, R = new Array(n).fill(''); R[0] = '✓'; A.step('Only index 0 is reachable.', A.arr('nums', a), A.arr('reachable', R, { hl: { 0: 'ok' } })); for (let i = 0; i < n; i++) { if (!R[i]) { A.step(`Index ${i} is not reachable: skip it.`, A.arr('nums', a, { hl: { [i]: 'bad' } }), A.arr('reachable', R)); continue; } const e = Math.min(n - 1, i + a[i]), h = {}; for (let j = i + 1; j <= e; j++) { R[j] = '✓'; h[j] = 'ok'; } A.step(e > i ? `From index ${i}, mark up to index ${e}.` : i === n - 1 ? 'The last index is reachable.' : `Index ${i} allows no jump.`, A.arr('nums', a, { hl: { [i]: 'cur' } }), A.arr('reachable', R, { hl: h })); } const o = !!R[n - 1]; A.step(o ? 'The end can be reached.' : 'The end cannot be reached.', A.text('Result', o, o ? 'ok' : 'bad'));
}
A.scenario('Reachable', '[2,3,1,1,4]', () => run([2, 3, 1, 1, 4]));
A.scenario('Stuck at a zero', '[3,2,1,0,4]', () => run([3, 2, 1, 0, 4]));
""",
        ),
        dict(
            name='Greedy reach',
            idea='Track the farthest index reachable so far; if you ever stand beyond it, you are stuck.',
            approach=r"""
**Greedy reach.** Keep `reach`, the farthest index reachable so far. Walk `i` left to right. If `i > reach` you can't get here,
so return `false`. Otherwise update `reach = max(reach, i + nums[i])`. Return `true` once `reach` covers the last index.

* Time: **O(n)** — each index is visited at most once.
* Space: **O(1)** — a single reach variable.
""",
            code=r"""
class JumpGame {
public:
    bool canJump(const std::vector<int>& nums) {
        int reach = 0;
        for (int i = 0; i < std::ssize(nums); ++i) {
            if (i > reach) {
                return false;
            }
            reach = std::max(reach, i + nums[i]);
            if (reach >= std::ssize(nums) - 1) {
                return true;
            }
        }
        return true;
    }
};
""",
            trace=r"""
function run(a) {
  let reach = 0;
  A.step('Track reach: the farthest index we can get to so far. Cells inside reach are shaded blue.', A.arr('nums', a, { hl: { 0: 'sel' } }), A.vars({ reach }));
  for (let i = 0; i < a.length; i++) {
    if (i > reach) { A.step(`Index ${i} is beyond reach ${reach}. We can never stand here, so the answer is false.`, A.arr('nums', a, { ptr: [[i, 'i'], [reach, 'reach']], hl: a.map((_, t) => [t, t <= reach ? 'sel' : t === i ? 'bad' : 'dim']) }), A.text('Result', 'false', 'bad')); return; }
    reach = Math.max(reach, i + a[i]);
    const hl = a.map((_, t) => [t, t <= reach ? 'sel' : '']); hl.push([i, 'cur']);
    A.step(`From index ${i} we can jump up to ${a[i]} steps, so reach becomes ${reach}.`, A.arr('nums', a, { ptr: [[i, 'i'], [Math.min(reach, a.length - 1), 'reach']], hl }), A.vars({ reach }));
    if (reach >= a.length - 1) { A.step('Reach covers the last index, so the answer is true.', A.arr('nums', a, { hl: a.map((_, t) => [t, 'ok']) }), A.text('Result', 'true', 'ok')); return; }
  }
}
A.scenario('Reachable', 'nums = [2,3,1,1,4]', () => run([2, 3, 1, 1, 4]));
A.scenario('Stuck at a zero', 'nums = [3,2,1,0,4]', () => run([3, 2, 1, 0, 4]));
A.scenario('Edge: a zero you can jump over', 'nums = [2,0,0]', () => run([2, 0, 0]));
""",
        ),
    ],
)
