"""62. Unique Paths"""

PROBLEM = dict(
    num=62,
    slug='unique-paths',
    title='Unique Paths',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
A robot on an `m × n` grid starts at the top-left and moves only right or down. How many unique paths reach the bottom-right corner?

**Example**
```
m = 3, n = 7 → 28,   m = 3, n = 2 → 3
```

**Constraints**
* `1 <= m, n <= 100`; the answer fits in 32 bits.
""",
    test=r"""
static UniquePaths solution;

static void counts(int m, int n, int expected) { expectEqual(expected, solution.uniquePaths(m, n)); }

TEST(countsTable) {
    counts(3, 7, 28);
    counts(3, 2, 3);
    counts(1, 1, 1);
    counts(10, 10, 48620);
}
""",
    versions=[
        dict(
            name='Combinatorics',
            idea='Every path is a sequence of (m−1) downs and (n−1) rights: choose where the downs go.',
            approach=r"""
**Binomial coefficient.** The answer is `C(m + n - 2, m - 1)`; compute it incrementally with `long long` to avoid overflow.

* Time: **O(min(m, n))** — one multiplication per step.
* Space: **O(1)** — one `long long`.
""",
            code=r"""
class UniquePaths {
public:
    int uniquePaths(int m, int n) {
        long long result = 1;
        int k = std::min(m, n) - 1, total = m + n - 2;
        for (int i = 1; i <= k; ++i) {
            result = result * (total - k + i) / i;
        }
        return static_cast<int>(result);
    }
};
""",
            tc='n',
            trace=r"""
function run(m, n) {
  const k = Math.min(m, n) - 1, total = m + n - 2; let r = 1;
  A.step(`A path is ${m - 1} downs and ${n - 1} rights in some order: choose ${k} positions out of ${total}.`, A.vars({ total, k }));
  for (let i = 1; i <= k; i++) { r = r * (total - k + i) / i; A.step(`Multiply by ${total - k + i} and divide by ${i}: ${r}.`, A.vars({ result: r })); }
  A.step(`C(${total}, ${k}) = ${r}.`, A.text('Result', r, 'ok'));
}
A.scenario('3 × 7', 'm = 3, n = 7', () => run(3, 7));
""",
        ),
        dict(
            name='One rolling row',
            idea='Paths into a cell = paths from above + paths from the left.',
            approach=r"""
**Row DP.** Start with a row of 1s (one way along the top edge). For each next row, `dp[j] += dp[j - 1]`.

* Time: **O(m·n)** — each cell once.
* Space: **O(n)** — one row.
""",
            code=r"""
class UniquePaths {
public:
    int uniquePaths(int m, int n) {
        std::vector<int> dp(n, 1);
        for (int i = 1; i < m; ++i) {
            for (int j = 1; j < n; ++j) dp[j] += dp[j - 1];
        }
        return dp[n - 1];
    }
};
""",
            trace=r"""
function run(m, n) {
  const g = [...Array(m)].map(() => new Array(n).fill(''));
  for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) {
    g[i][j] = i === 0 || j === 0 ? 1 : g[i - 1][j] + g[i][j - 1];
    A.step(i === 0 || j === 0 ? `(${i},${j}) is on the top or left edge: only 1 way.` : `(${i},${j}) = ${g[i - 1][j]} from above + ${g[i][j - 1]} from the left = ${g[i][j]}.`, A.grid('paths', g, { hl: { [`${i},${j}`]: 'cur', ...(i && j ? { [`${i - 1},${j}`]: 'sel', [`${i},${j - 1}`]: 'sel' } : {}) } }));
  }
  A.step(`${g[m - 1][n - 1]} unique paths.`, A.text('Result', g[m - 1][n - 1], 'ok'));
}
A.scenario('3 × 4', 'm = 3, n = 4', () => run(3, 4));
""",
        ),
    ],
)
