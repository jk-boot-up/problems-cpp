"""3471. Find the Largest Almost Missing Integer"""

PROBLEM = dict(
    num=3471,
    slug='find-the-largest-almost-missing-integer',
    title='Find the Largest Almost Missing Integer',
    diff='Easy',
    topic='Counting',
    spec=r"""
A number is almost missing if it occurs in exactly one subarray of length `k`. Return the largest almost missing number, or `-1`.

**Example**
```
[3,9,2,1,7], k = 3   → 7
[3,9,7,2,1,7], k = 4 → 3
[0,0], k = 1         → -1
```

**Constraints**
* `1 <= k <= n <= 50`, values from `0` to `50`
""",
    test=r"""
static AlmostMissing solution;

TEST(examples) {
    expectEqual(7, solution.largestInteger({3, 9, 2, 1, 7}, 3));
    expectEqual(3, solution.largestInteger({3, 9, 7, 2, 1, 7}, 4));
    expectEqual(-1, solution.largestInteger({0, 0}, 1));
    expectEqual(4, solution.largestInteger({4, 4}, 2));
}
""",
    versions=[
        dict(
            name='Look at every window',
            idea='Count for each value in how many windows it occurs.',
            approach=r"""
**Definition as code.** For each value, go through the array and note in how many windows it lies: windows that contain it more than once count only once.

* Time: **O(n · k)** — all windows with all their numbers.
* Space: **O(1)** — two arrays with 51 entries.
""",
            code=r"""
class AlmostMissing {
public:
    int largestInteger(const std::vector<int>& nums, int k) {
        std::vector<int> windows(51);
        std::vector<int> last(51);
        for (int start = 0; start + k <= std::ssize(nums); ++start) {
            for (int i = start; i < start + k; ++i) {
                if (last[nums[i]] == start + 1) continue;  // already counted in this window
                last[nums[i]] = start + 1;
                ++windows[nums[i]];
            }
        }
        int best = 50;
        while (best >= 0 && windows[best] != 1) --best;
        return best;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(a, k) {
  const W = {}; A.step(`All windows of length ${k}.`, A.arr('nums', a)); for (let s = 0; s + k <= a.length; s++) { const S = new Set(a.slice(s, s + k)); S.forEach(x => (W[x] = (W[x] || 0) + 1)); A.step(`Window from ${s}: count ${[...S].join(', ')} once each.`, A.arr('nums', a, { range: [s, s + k - 1] }), A.map('windows per value', W)); } const C = Object.keys(W).map(Number).filter(x => W[x] === 1), b = C.length ? Math.max(...C) : -1; A.step(C.length ? `In exactly one window: ${C.join(', ')}.` : 'No number is in exactly one window.', A.map('windows per value', W, { hl: b })); A.step(b < 0 ? 'No such number.' : `${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Both ends are possible', 'k = 3', () => run([3, 9, 2, 1, 7], 3));
A.scenario('Last number repeats', 'k = 4', () => run([3, 9, 7, 2, 1, 7], 4));
""",
        ),
        dict(
            name='Only the ends matter',
            idea='A number inside the array belongs to several windows, so only the first and last one can be the answer.',
            approach=r"""
**Three cases.** For `k == n`, there is only one window: take the maximum. For `k == 1`, every number that occurs once counts. Otherwise, each inner index lies in at least two windows; only the first and the last number can be in exactly one, and only if they do not occur again.

* Time: **O(n)** — count once, look once.
* Space: **O(1)** — 51 counters.
""",
            code=r"""
class AlmostMissing {
public:
    int largestInteger(const std::vector<int>& nums, int k) {
        int n = std::ssize(nums), best = -1;
        std::vector<int> count(51);
        for (int x : nums) ++count[x];
        for (int i = 0; i < n; ++i) {
            bool possible = k == n || (count[nums[i]] == 1 && (k == 1 || i == 0 || i == n - 1));
            if (possible) best = std::max(best, nums[i]);
        }
        return best;
    }
};
""",
            trace=r"""
function run(a, k) {
  const n = a.length, C = {}; a.forEach(x => (C[x] = (C[x] || 0) + 1)); let b = -1; A.step(`Windows of length ${k}.`, A.arr('nums', a), A.map('count', C)); A.step(k === n ? 'There is only one window: every number counts.' : k === 1 ? 'Each window is one number: it must occur once.' : 'Inner numbers lie in several windows.', A.arr('windows at each index', a.map((_, i) => Math.min(i, n - k) - Math.max(0, i - k + 1) + 1))); a.forEach((x, i) => { const e = k === 1 || i === 0 || i === n - 1, o = k === n || (C[x] === 1 && e); if (o) b = Math.max(b, x); A.step(`${x}: ${o ? 'in exactly one window' : e ? `occurs ${C[x]} times` : 'inside the array, in several windows'}.`, A.arr('nums', a, { hl: { [i]: o ? 'ok' : 'bad' } }), A.vars({ best: b })); }); A.step(b < 0 ? 'No such number.' : `${b}.`, A.text('Result', b, b < 0 ? 'bad' : 'ok'));
}
A.scenario('Both ends are possible', 'k = 3', () => run([3, 9, 2, 1, 7], 3));
A.scenario('Last number repeats', 'k = 4', () => run([3, 9, 7, 2, 1, 7], 4));
""",
        ),
    ],
)
