"""1326. Minimum Number of Taps to Open to Water a Garden"""

PROBLEM = dict(
    num=1326,
    slug='minimum-number-of-taps-to-open-to-water-a-garden',
    title='Minimum Number of Taps to Open to Water a Garden',
    diff='Hard',
    topic='Greedy',
    spec=r"""
A garden runs from 0 to `n` with a tap at every integer point. Tap `i` waters `[i - ranges[i], i + ranges[i]]`. Return the minimum number of taps to open so the whole garden is watered, or
-1.

**Example**
```
n = 5, ranges = [3,4,1,1,0,0] → 1
n = 3, ranges = [0,0,0,0]     → -1
```

**Constraints**
* `1 <= n <= 10^4`, `0 <= ranges[i] <= 100`
""",
    test=r"""
static MinTapsToWaterGarden solution;

TEST(examples) {
    expectEqual(1, solution.minTaps(5, {3, 4, 1, 1, 0, 0}));
    expectEqual(-1, solution.minTaps(3, {0, 0, 0, 0}));
    expectEqual(3, solution.minTaps(7, {1, 2, 1, 0, 2, 1, 0, 1}));
    expectEqual(2, solution.minTaps(8, {4, 0, 0, 0, 0, 0, 0, 0, 4}));
}
""",
    versions=[
        dict(
            name='DP over the covered length',
            idea='dp[x] is the fewest taps that water 0 to x; each tap improves every point in its range.',
            approach=r"""
**Relax ranges.** Handle taps from left to right. A tap covering `[l, r]` can water up to any `x` in it at the cost `dp[l] + 1`, since everything up to `l` is watered already.

* Time: **O(n · R)** — `R` is the largest range.
* Space: **O(n)** — the table.
""",
            code=r"""
class MinTapsToWaterGarden {
public:
    int minTaps(int n, const std::vector<int>& ranges) {
        std::vector<int> dp(n + 1, n + 2);
        dp[0] = 0;
        for (int i = 0; i <= n; ++i) {
            int l = std::max(0, i - ranges[i]), r = std::min(n, i + ranges[i]);
            for (int x = l + 1; x <= r; ++x) dp[x] = std::min(dp[x], dp[l] + 1);
        }
        return dp[n] > n + 1 ? -1 : dp[n];
    }
};
""",
            tc='n2',
            sc='n',
            trace=r"""
function run(n, r) {
  const dp = new Array(n + 1).fill('∞'); dp[0] = 0; const v = x => x === '∞' ? 1e9 : x; A.step('dp[x] is the fewest taps that water 0 to x.', A.arr('ranges', r), A.arr('dp', dp));
  r.forEach((x, i) => { const l = Math.max(0, i - x), e = Math.min(n, i + x); for (let k = l + 1; k <= e; k++) if (v(dp[l]) + 1 < v(dp[k])) dp[k] = v(dp[l]) + 1; A.step(`Tap ${i} covers ${l} to ${e}: these points cost at most dp[${l}] + 1.`, A.arr('ranges', r, { hl: { [i]: 'cur' } }), A.arr('dp', dp, { range: [l, e] })); });
  const a = dp[n] === '∞' ? -1 : dp[n]; A.step(`dp[${n}] gives ${a}.`, A.text('Result', a, a < 0 ? 'bad' : 'ok'));
}
A.scenario('Three taps', 'n = 7', () => run(7, [1, 2, 1, 0, 2, 1, 0, 1]));
""",
        ),
        dict(
            name='Greedy reach',
            idea='For each left end remember how far right a tap can reach, then jump greedily like in Jump Game II.',
            approach=r"""
**Jump game in disguise.** `reach[l]` is the farthest right end among taps whose left end is `l`. Move along the garden, tracking the farthest reachable point. When the current tap's coverage
ends, open the tap that got that farthest point. If it does not get past the current point, there is a dry gap.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the reach array.
""",
            code=r"""
class MinTapsToWaterGarden {
public:
    int minTaps(int n, const std::vector<int>& ranges) {
        std::vector<int> reach(n + 1);
        for (int i = 0; i <= n; ++i) {
            int l = std::max(0, i - ranges[i]);
            reach[l] = std::max(reach[l], std::min(n, i + ranges[i]));
        }
        int taps = 0, end = 0, farthest = 0;
        for (int i = 0; i < n; ++i) {
            farthest = std::max(farthest, reach[i]);
            if (i == end) {
                if (farthest <= i) return -1;
                ++taps;
                end = farthest;
            }
        }
        return taps;
    }
};
""",
            trace=r"""
function run(n, r) {
  const R = new Array(n + 1).fill(0); r.forEach((x, i) => { const l = Math.max(0, i - x); R[l] = Math.max(R[l], Math.min(n, i + x)); });
  A.step('For every left end, keep the farthest right end of any tap starting there.', A.arr('ranges', r), A.arr('reach', R)); let taps = 0, end = 0, far = 0;
  for (let i = 0; i < n; i++) { far = Math.max(far, R[i]); if (i === end) { if (far <= i) { A.step(`Watered up to ${i} and no tap goes further: a dry gap.`, A.arr('reach', R, { hl: { [i]: 'bad' } }), A.text('Result', -1, 'bad')); return; } taps++; end = far; A.step(`Coverage ends at ${i}. Open the tap that reaches ${far}.`, A.arr('reach', R, { range: [0, i], hl: { [i]: 'cur' } }), A.vars({ taps, 'watered up to': end })); } else A.step(`Point ${i} is already wet. Farthest reach known: ${far}.`, A.arr('reach', R, { hl: { [i]: 'sel' } }), A.vars({ taps, farthest: far })); }
  A.step(`${taps} tap${taps === 1 ? '' : 's'} water everything.`, A.text('Result', taps, 'ok'));
}
A.scenario('One tap is enough', 'n = 5', () => run(5, [3, 4, 1, 1, 0, 0]));
A.scenario('Three taps', 'n = 7', () => run(7, [1, 2, 1, 0, 2, 1, 0, 1]));
A.scenario('Dry gap', 'n = 4, ranges = [1,1,0,0,0]', () => run(4, [1, 1, 0, 0, 0]));
""",
        ),
    ],
)
