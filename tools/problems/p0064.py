"""64. Minimum Path Sum"""

PROBLEM = dict(
    num=64,
    slug='minimum-path-sum',
    title='Minimum Path Sum',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Given an `m × n` grid of non-negative numbers, find a path from the top-left to the bottom-right, moving only **right** or **down**,
that minimizes the sum of the numbers along it. Return that sum.

**Example**
```
[[1,3,1],
 [1,5,1],
 [4,2,1]]  → 7   (1 → 3 → 1 → 1 → 1)
```

**Constraints**
* `1 <= m, n <= 200`; `0 <= grid[i][j] <= 200`
""",
    test=r"""
static MinimumPathSum solution;

TEST(square) { expectEqual(7, solution.minPathSum({{1, 3, 1}, {1, 5, 1}, {4, 2, 1}})); }

TEST(wide) { expectEqual(12, solution.minPathSum({{1, 2, 3}, {4, 5, 6}})); }

TEST(single) { expectEqual(5, solution.minPathSum({{5}})); }
""",
    versions=[
        dict(
            name='Full DP table',
            idea='dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1]) in a full m × n table.',
            approach=r"""
**2D table.** Same recurrence, storing every cell's best sum (also lets you rebuild the path).

* Time: **O(m·n)** — each cell once.
* Space: **O(m·n)** — the table.
""",
            code=r"""
class MinimumPathSum {
public:
    int minPathSum(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<std::vector<int>> dp(m, std::vector<int>(n));
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                int best = (i == 0 && j == 0) ? 0 : INT_MAX;
                if (i > 0) best = std::min(best, dp[i - 1][j]);
                if (j > 0) best = std::min(best, dp[i][j - 1]);
                dp[i][j] = best + grid[i][j];
            }
        }
        return dp[m - 1][n - 1];
    }
};
""",
            tc='n2',
            sc='n2',
            trace=r"""
const dpGrid = (label, dp, hl, rowHead, colHead) => {
  const g = [[''].concat(colHead)].concat(dp.map((r, i) => [rowHead[i]].concat(r.map(v => (v === Infinity ? '∞' : v === null || v === undefined ? '' : v === true ? 'T' : v === false ? 'F' : v)))));
  const o = []; Object.entries(hl || {}).forEach(([k, c]) => { const [i, j] = k.split(',').map(Number); o.push([`${i + 1},${j + 1}`, c]); });
  for (let j = 0; j <= colHead.length; j++) o.push([`0,${j}`, 'dim']); for (let i = 1; i <= rowHead.length; i++) o.push([`${i},0`, 'dim']);
  return A.grid(label, g, { hl: o });
};

function run(g) {
  const m = g.length, n = g[0].length, dp = g.map(r => r.map(() => null));
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    const best = Math.min(i ? dp[i - 1][j] : Infinity, j ? dp[i][j - 1] : Infinity);
    dp[i][j] = (i || j ? best : 0) + g[i][j];
    A.step(`dp[${i}][${j}] = ${dp[i][j]}.`, dpGrid('dp', dp, { [`${i},${j}`]: 'cur' }, g.map((_, r) => `r${r}`), g[0].map((_, c) => `c${c}`)));
  }
  A.step(`Answer: ${dp[m - 1][n - 1]}. The full table costs O(m·n) space.`, A.text('Result', dp[m - 1][n - 1], 'ok'));
}
A.scenario('3 × 3', '[[1,3,1],[1,5,1],[4,2,1]]', () => run([[1, 3, 1], [1, 5, 1], [4, 2, 1]]));
""",
        ),
        dict(
            name='One rolling row',
            idea="Each cell's cheapest path comes from the cheaper of its top and left neighbours.",
            approach=r"""
**Row DP.** `dp[j]` holds the best sum to the current row's column `j`. Going left to right, `dp[j] = grid[i][j] + min(dp[j] (from above),
dp[j-1] (from the left))`, with edge cells having only one choice.

* Time: **O(m·n)** — each cell once.
* Space: **O(n)** — one row.
""",
            code=r"""
class MinimumPathSum {
public:
    int minPathSum(const std::vector<std::vector<int>>& grid) {
        int m = std::ssize(grid), n = std::ssize(grid[0]);
        std::vector<int> dp(n);
        for (int i = 0; i < m; ++i) {
            for (int j = 0; j < n; ++j) {
                if (i == 0 && j == 0) dp[j] = grid[0][0];
                else if (i == 0) dp[j] = dp[j - 1] + grid[i][j];
                else if (j == 0) dp[j] = dp[j] + grid[i][j];
                else dp[j] = std::min(dp[j], dp[j - 1]) + grid[i][j];
            }
        }
        return dp[n - 1];
    }
};
""",
            trace=r"""
function run(g) {
  const m = g.length, n = g[0].length, dp = new Array(n).fill('');
  A.step('Fill row by row. Each cell adds the cheaper of the path arriving from above and the path arriving from the left.', A.grid('grid', g), A.arr('dp (current row)', dp));
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    const up = i ? dp[j] : Infinity, left = j ? dp[j - 1] : Infinity;
    dp[j] = (i || j ? Math.min(up, left) : 0) + g[i][j];
    A.step(i || j ? `(${i},${j}): min(from above ${up === Infinity ? '—' : up}, from left ${left === Infinity ? '—' : left}) + ${g[i][j]} = ${dp[j]}.` : `Start at (0,0): ${dp[0]}.`, A.grid('grid', g, { hl: { [`${i},${j}`]: 'cur', ...(i ? { [`${i - 1},${j}`]: up <= left ? 'ok' : 'sel' } : {}), ...(j ? { [`${i},${j - 1}`]: left < up ? 'ok' : 'sel' } : {}) } }), A.arr('dp (current row)', dp, { hl: { [j]: 'ok' } }));
  }
  A.step(`The minimum path sum is ${dp[n - 1]}.`, A.text('Result', dp[n - 1], 'ok'));
}
A.scenario('3 × 3', '[[1,3,1],[1,5,1],[4,2,1]]', () => run([[1, 3, 1], [1, 5, 1], [4, 2, 1]]));
""",
        ),
    ],
)
