"""312. Burst Balloons"""

PROBLEM = dict(
    num=312,
    slug='burst-balloons',
    title='Burst Balloons',
    diff='Hard',
    topic='Multidimensional DP',
    spec=r"""
Bursting balloon `i` earns `nums[left] * nums[i] * nums[right]`, where `left` and `right` are its current neighbours (out of range counts
as 1). Burst all balloons to collect the maximum total.

**Example**
```
[3,1,5,8] → 167   (3·1·5 + 3·5·8 + 1·3·8 + 1·8·1)
[1,5]     → 10
```

**Constraints**
* `1 <= n <= 300`; `0 <= nums[i] <= 100`
""",
    test=r"""
static BurstBalloons solution;

TEST(examples) {
    expectEqual(167, solution.maxCoins({3, 1, 5, 8}));
    expectEqual(10, solution.maxCoins({1, 5}));
    expectEqual(7, solution.maxCoins({7}));
}
""",
    versions=[
        dict(
            name='Try all orders',
            idea='Burst each remaining balloon first and solve the rest.',
            approach=r"""
**Brute force.** Choose a balloon, multiply it with its present neighbours, remove it, and continue with the shorter row. The value depends on which balloons are left, not on a simple range, so this direction does not lead to a small table.

* Time: **O(n! · n)** — all orders with copies of the row.
* Space: **O(n²)** — recursion depth with one copy each.
""",
            code=r"""
class BurstBalloons {
public:
    int maxCoins(const std::vector<int>& nums) {
        std::vector<int> row(nums.begin(), nums.end());
        return best(row);
    }

private:
    int best(const std::vector<int>& row) {
        int most = 0;
        for (int i = 0; i < std::ssize(row); ++i) {
            int coins = row[i] * (i > 0 ? row[i - 1] : 1) * (i + 1 < std::ssize(row) ? row[i + 1] : 1);
            std::vector<int> rest = row;
            rest.erase(rest.begin() + i);
            most = std::max(most, coins + best(rest));
        }
        return most;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(a) {
  let n = 0, b = 0, W = []; A.step('Try every order.', A.arr('nums', a)); const f = (r, t, P) => { if (!r.length) { n++; const m = t > b; if (m) { b = t; W = P; } A.step(`Order ${P.join(', ')}: ${t} coins${m ? ', a new maximum' : ''}.`, A.arr('order of bursting', P, { hl: m ? Object.fromEntries(P.map((_, i) => [i, 'ok'])) : {} }), A.vars({ orders: n, best: b })); return; } r.forEach((x, i) => f([...r.slice(0, i), ...r.slice(i + 1)], t + x * (r[i - 1] ?? 1) * (r[i + 1] ?? 1), [...P, x])); }; f(a, 0, []); let r = a.slice(), t = 0; for (const x of W) { const i = r.indexOf(x), c = x * (r[i - 1] ?? 1) * (r[i + 1] ?? 1); t += c; A.step(`Best order: burst ${x} for ${r[i - 1] ?? 1} · ${x} · ${r[i + 1] ?? 1} = ${c}.`, A.arr('row', r, { hl: { [i]: 'cur' } }), A.vars({ coins: t })); r.splice(i, 1); } A.step(`${b} coins.`, A.text('Result', b, 'ok'));
}
A.scenario('Four balloons', '[3,1,5,8]', () => run([3, 1, 5, 8]));
A.scenario('Three balloons', '[2,4,3]', () => run([2, 4, 3]));
""",
        ),
        dict(
            name='Interval DP on the last balloon',
            idea="Think about the LAST balloon burst in an interval: its neighbours are then the interval's fixed boundaries.",
            approach=r"""
**Interval DP.** Pad with 1s: `a = [1, nums…, 1]`. `dp[l][r]` = best coins from bursting everything strictly between `l` and `r`. If `k`
is the last one burst there, its neighbours are `a[l]` and `a[r]`: `dp[l][r] = max(dp[l][k] + a[l]·a[k]·a[r] + dp[k][r])`. Fill by
increasing gap.

* Time: **O(n³)** — n² intervals × n choices of k.
* Space: **O(n²)** — the table.
""",
            code=r"""
class BurstBalloons {
public:
    int maxCoins(const std::vector<int>& nums) {
        int n = std::ssize(nums) + 2;
        std::vector<int> a(n);
        a[0] = a[n - 1] = 1;
        std::copy_n(nums.begin(), std::ssize(nums), a.begin() + 1);
        std::vector<std::vector<int>> dp(n, std::vector<int>(n));
        for (int gap = 2; gap < n; ++gap) {
            for (int l = 0; l + gap < n; ++l) {
                int r = l + gap;
                for (int k = l + 1; k < r; ++k) {
                    dp[l][r] = std::max(dp[l][r], dp[l][k] + a[l] * a[k] * a[r] + dp[k][r]);
                }
            }
        }
        return dp[0][n - 1];
    }
};
""",
            trace=r"""
function run(nums) {
  const a = [1, ...nums, 1], n = a.length, dp = [...Array(n)].map(() => new Array(n).fill(0));
  const show = () => A.grid('dp[l][r] (best between l and r)', dp.map((r, i) => r.map((v, j) => (j > i + 1 ? v : ''))));
  A.step(`Pad with 1s: [${a}]. dp[l][r] is the best score for bursting everything strictly between l and r.`, A.arr('padded', a), show());
  for (let gap = 2; gap < n; gap++) for (let l = 0; l + gap < n; l++) {
    const r = l + gap; let bk = -1;
    for (let k = l + 1; k < r; k++) { const v = dp[l][k] + a[l] * a[k] * a[r] + dp[k][r]; if (v > dp[l][r]) { dp[l][r] = v; bk = k; } }
    A.step(`Between ${l} and ${r}: bursting ${a[bk]} last (with neighbours ${a[l]} and ${a[r]}) is best: ${dp[l][r]}.`, A.arr('padded', a, { range: [l, r], hl: { [bk]: 'ok', [l]: 'sel', [r]: 'sel' } }), A.grid('dp[l][r] (best between l and r)', dp.map((rw, i) => rw.map((v, j) => (j > i + 1 ? v : ''))), { hl: { [`${l},${r}`]: 'cur' } }));
  }
  A.step(`Maximum coins: ${dp[0][n - 1]}.`, A.text('Result', dp[0][n - 1], 'ok'));
}
A.scenario('Classic', 'nums = [3,1,5,8]', () => run([3, 1, 5, 8]));
""",
        ),
    ],
)
