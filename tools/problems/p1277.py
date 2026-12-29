"""1277. Count Square Submatrices with All Ones"""

PROBLEM = dict(
    num=1277,
    slug='count-square-submatrices-with-all-ones',
    title='Count Square Submatrices with All Ones',
    diff='Medium',
    topic='Multidimensional DP',
    spec=r"""
Return how many square submatrices of a binary matrix contain only ones.

**Example**
```
[[0,1,1,1],[1,1,1,1],[0,1,1,1]] → 15
[[1,0,1],[1,1,0],[1,1,0]]       → 7
```

**Constraints**
* `1 <= m, n <= 300`
""",
    test=r"""
static CountSquareSubmatrices solution;

TEST(examples) {
    expectEqual(15, solution.countSquares({{0, 1, 1, 1}, {1, 1, 1, 1}, {0, 1, 1, 1}}));
    expectEqual(7, solution.countSquares({{1, 0, 1}, {1, 1, 0}, {1, 1, 0}}));
    expectEqual(0, solution.countSquares({{0}}));
    expectEqual(5, solution.countSquares({{1, 1}, {1, 1}}));
}
""",
    versions=[
        dict(
            name='Grow a square from each corner',
            idea='For every top-left corner, enlarge the square while the new border is all ones.',
            approach=r"""
**Check only the new border.** A square of side `k + 1` is valid if the one of side `k` was and the added row and column hold only ones.

* Time: **O(m · n · min(m, n)²)** — each border cell of each growing square.
* Space: **O(1)**
""",
            code=r"""
class CountSquareSubmatrices {
public:
    int countSquares(const std::vector<std::vector<int>>& matrix) {
        int total = 0;
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c)
                for (int k = 0; border(matrix, r, c, k); ++k) ++total;
        return total;
    }

private:
    bool border(const std::vector<std::vector<int>>& a, int r, int c, int k) {
        if (r + k >= std::ssize(a) || c + k >= std::ssize(a[0])) return false;
        for (int i = 0; i <= k; ++i)
            if (a[r + k][c + i] == 0 || a[r + i][c + k] == 0) return false;
        return true;
    }
};
""",
            tc='exp',
            sc='1',
            trace=r"""
function run(M) {
  let t = 0; A.step('Take each cell as the top-left corner and grow.', A.grid('matrix', M)); M.forEach((r, i) => r.forEach((_, j) => { let k = 0; const ok = s => { for (let p = 0; p <= s; p++) for (let q = 0; q <= s; q++) if (!M[i + p]?.[j + q]) return false; return true; }; while (ok(k)) k++; t += k; const hl = {}; for (let p = 0; p < k; p++) for (let q = 0; q < k; q++) hl[`${i + p},${j + q}`] = 'ok'; A.step(`Corner (${i}, ${j}): ${k} square${k === 1 ? '' : 's'}.`, A.grid('matrix', M, { hl: k ? hl : { [`${i},${j}`]: 'bad' } }), A.vars({ total: t })); })); A.step(`${t} squares.`, A.text('Result', t, 'ok'));
}
A.scenario('Few squares', '3 × 3', () => run([[1, 0, 1], [1, 1, 0], [1, 1, 0]]));
""",
        ),
        dict(
            name='DP on the bottom-right corner',
            idea='The largest square ending at a cell also tells how many squares end there.',
            approach=r"""
**Side length per corner.** `side(r, c)` is the side of the largest all-one square whose bottom-right corner is `(r, c)`: 1 plus the minimum of the three neighbours above, left and diagonal. Exactly that many squares end at this cell, one for every size. Sum them up, keeping only one row.

* Time: **O(m · n)** — each cell once.
* Space: **O(n)** — one row.
""",
            code=r"""
class CountSquareSubmatrices {
public:
    int countSquares(const std::vector<std::vector<int>>& matrix) {
        int n = std::ssize(matrix[0]), total = 0;
        std::vector<int> side(n + 1);
        for (const std::vector<int>& row : matrix) {
            int diagonal = 0;
            for (int c = 1; c <= n; ++c) {
                int above = side[c];
                side[c] = row[c - 1] == 0 ? 0 : 1 + std::min(diagonal, std::min(above, side[c - 1]));
                total += side[c];
                diagonal = above;
            }
        }
        return total;
    }
};
""",
            trace=r"""
function run(M) {
  const d = M.map(r => r.map(() => '')); let t = 0; A.step('For each cell, find the largest square that ends there.', A.grid('matrix', M)); M.forEach((r, i) => r.forEach((x, j) => { const a = d[i - 1]?.[j] || 0, b = d[i][j - 1] || 0, c = d[i - 1]?.[j - 1] || 0; d[i][j] = x ? 1 + Math.min(a, b, c) : 0; t += d[i][j]; const hl = {}; for (let p = 0; p < d[i][j]; p++) for (let q = 0; q < d[i][j]; q++) hl[`${i - p},${j - q}`] = 'ok'; A.step(x ? `(${i}, ${j}): 1 + min(${a}, ${b}, ${c}) = ${d[i][j]} square${d[i][j] > 1 ? 's' : ''} end${d[i][j] > 1 ? '' : 's'} here.` : `(${i}, ${j}) is 0: no square.`, A.grid('matrix', M, { hl: x ? hl : { [`${i},${j}`]: 'bad' } }), A.grid('largest side', d, { hl: { [`${i},${j}`]: 'cur' } }), A.vars({ total: t })); })); A.step(`${t} squares.`, A.text('Result', t, 'ok'));
}
A.scenario('Many squares', '3 × 4', () => run([[0, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]));
A.scenario('Few squares', '3 × 3', () => run([[1, 0, 1], [1, 1, 0], [1, 1, 0]]));
""",
        ),
    ],
)
