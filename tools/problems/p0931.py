"""931. Minimum Falling Path Sum"""

PROBLEM = dict(
    num=931,
    slug='minimum-falling-path-sum',
    title='Minimum Falling Path Sum',
    diff='Medium',
    topic='Dynamic Programming',
    spec=r"""
In an `n × n` matrix, a **falling path** starts anywhere in the first row and moves down one row at a time, to the cell directly below
or diagonally left/right. Return the minimum sum of a falling path.

**Example**
```
[[2,1,3],[6,5,4],[7,8,9]] → 13   (1 → 5 → 7  or  1 → 4 → 8)
[[-19,57],[-40,-5]]       → -59
```

**Constraints**
* `1 <= n <= 100`, `-100 <= matrix[i][j] <= 100`
""",
    test=r"""
static MinimumFallingPathSum solution;

TEST(examples) {
    expectEqual(13, solution.minFallingPathSum({{2, 1, 3}, {6, 5, 4}, {7, 8, 9}}));
    expectEqual(-59, solution.minFallingPathSum({{-19, 57}, {-40, -5}}));
    expectEqual(7, solution.minFallingPathSum({{7}}));
}
""",
    versions=[
        dict(
            name='Recursion',
            idea='From each cell, go to the three cells below.',
            approach=r"""
**Direct translation.** The best path from a cell is its value plus the smallest path from below. Cells in the middle are reached by many paths and are computed again each time.

* Time: **O(n · 3ⁿ)** — `n` starts with up to three choices per row.
* Space: **O(n)** — recursion depth.
""",
            code=r"""
class MinimumFallingPathSum {
public:
    int minFallingPathSum(const std::vector<std::vector<int>>& matrix) {
        int best = INT_MAX;
        for (int c = 0; c < std::ssize(matrix); ++c) best = std::min(best, fall(matrix, 0, c));
        return best;
    }

private:
    int fall(const std::vector<std::vector<int>>& m, int r, int c) {
        if (r == std::ssize(m)) return 0;
        int below = INT_MAX;
        for (int next = std::max(0, c - 1); next <= std::min(static_cast<int>(m.size()) - 1, c + 1); ++next)
            below = std::min(below, fall(m, r + 1, next));
        return m[r][c] + below;
    }
};
""",
            tc='exp',
            sc='n',
            trace=r"""
function run(M) {
  const n = M.length; let b = Infinity, B = null, k = 0; A.step('Try all ways down.', A.grid('matrix', M)); const f = (r, c, s, P) => { s += M[r][c]; P = [...P, `${r},${c}`]; if (r === n - 1) { k++; const o = s < b; if (o) { b = s; B = P; } A.step(`${P.map(p => { const [x, y] = p.split(','); return M[x][y]; }).join(' + ')} = ${s}${o ? ', the best so far' : ''}.`, A.grid('matrix', M, { hl: Object.fromEntries(P.map(p => [p, o ? 'ok' : 'sel'])) }), A.vars({ ways: k, best: b })); return; } for (let d = Math.max(0, c - 1); d <= Math.min(n - 1, c + 1); d++) f(r + 1, d, s, P); }; for (let c = 0; c < n; c++) f(0, c, 0, []); A.step(`Smallest sum ${b}.`, A.grid('matrix', M, { hl: Object.fromEntries(B.map(p => [p, 'ok'])) }), A.text('Result', b, 'ok'));
}
A.scenario('Three rows', '3 × 3', () => run([[2, 1, 3], [6, 5, 4], [7, 8, 9]]));
""",
        ),
        dict(
            name='Row-by-row DP',
            idea='Row by row, each cell adds the cheapest of the up to three cells above it.',
            approach=r"""
**DP.** `best[c]` is the cheapest path ending at column `c` of the current row. For the next row, each cell adds
`min(best[c-1], best[c], best[c+1])` (where they exist). The answer is the minimum of the last row.

* Time: **O(n²)** — each of the `n²` cells looks at three cells above.
* Space: **O(n)** — two rows.
""",
            code=r"""
class MinimumFallingPathSum {
public:
    int minFallingPathSum(const std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix);
        std::vector<int> best = matrix[0];
        for (int r = 1; r < n; ++r) {
            std::vector<int> next(n);
            for (int c = 0; c < n; ++c) {
                int above = best[c];
                if (c > 0) above = std::min(above, best[c - 1]);
                if (c < n - 1) above = std::min(above, best[c + 1]);
                next[c] = matrix[r][c] + above;
            }
            best = std::move(next);
        }
        int ans = INT_MAX;
        for (int v : best) ans = std::min(ans, v);
        return ans;
    }
};
""",
            trace=r"""
function run(m) {
  const n = m.length, dp = [m[0].slice()];
  A.step('The first row costs just its own values.', A.grid('matrix', m, { hl: Object.fromEntries(m[0].map((_, c) => [`0,${c}`, 'cur'])) }), A.grid('best', dp));
  for (let r = 1; r < n; r++) {
    const row = m[r].map((v, c) => v + Math.min(dp[r - 1][c], c > 0 ? dp[r - 1][c - 1] : Infinity, c < n - 1 ? dp[r - 1][c + 1] : Infinity));
    dp.push(row);
    A.step(`Row ${r}: each cell adds the cheapest of the up-to-three cells above it.`, A.grid('matrix', m, { hl: Object.fromEntries(m[r].map((_, c) => [`${r},${c}`, 'cur'])) }), A.grid('best', dp, { hl: Object.fromEntries(row.map((_, c) => [`${r},${c}`, 'ok'])) }));
  }
  const ans = Math.min(...dp[n - 1]);
  A.step(`The cheapest cell of the last row: ${ans}.`, A.grid('best', dp, { hl: { [`${n - 1},${dp[n - 1].indexOf(ans)}`]: 'ok' } }), A.text('Result', ans, 'ok'));
}
A.scenario('Example', '3 × 3', () => run([[2, 1, 3], [6, 5, 4], [7, 8, 9]]));
""",
        ),
    ],
)
