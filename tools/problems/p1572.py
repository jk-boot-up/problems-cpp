"""1572. Matrix Diagonal Sum"""

PROBLEM = dict(
    num=1572,
    slug='matrix-diagonal-sum',
    title='Matrix Diagonal Sum',
    diff='Easy',
    topic='Matrix',
    spec=r"""
Return the sum of a square matrix's primary diagonal and secondary diagonal, counting the shared centre element (odd `n`) only once.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → 25   (1 + 5 + 9 + 3 + 7)
[[1,1,1,1],[1,1,1,1],[1,1,1,1],[1,1,1,1]] → 8
```

**Constraints**
* `1 <= n <= 100`
""",
    test=r"""
static MatrixDiagonalSum solution;

TEST(examples) {
    expectEqual(25, solution.diagonalSum({{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}));
    expectEqual(8, solution.diagonalSum({{1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}, {1, 1, 1, 1}}));
    expectEqual(5, solution.diagonalSum({{5}}));
}
""",
    versions=[
        dict(
            name='Look at all cells',
            idea='Add a cell if it lies on one of the diagonals.',
            approach=r"""
**Brute force.** On the main diagonal, row and column are equal; on the other one, their sum is `n - 1`. With "or", the centre is counted once only.

* Time: **O(n²)** — all cells, although only `2n` matter.
* Space: **O(1)**
""",
            code=r"""
class MatrixDiagonalSum {
public:
    int diagonalSum(const std::vector<std::vector<int>>& mat) {
        int n = std::ssize(mat), sum = 0;
        for (int r = 0; r < n; ++r)
            for (int c = 0; c < n; ++c)
                if (r == c || r + c == n - 1) sum += mat[r][c];
        return sum;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(M) {
  const n = M.length, H = {}; let s = 0; A.step('Test every cell.', A.grid('mat', M)); M.forEach((q, r) => q.forEach((x, c) => { const a = r === c, b = r + c === n - 1; if (a || b) { s += x; H[`${r},${c}`] = 'ok'; } A.step(a && b ? `${x} lies on both diagonals: add it once.` : a ? `${x} lies on the main diagonal.` : b ? `${x} lies on the other diagonal.` : `${x} lies on no diagonal.`, A.grid('mat', M, { hl: { ...H, [`${r},${c}`]: a || b ? 'cur' : 'bad' } }), A.vars({ sum: s })); })); A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Three rows', '3 × 3 matrix', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
A.scenario('Two rows', '2 × 2 matrix', () => run([[4, 1], [2, 5]]));
""",
        ),
        dict(
            name='One pass over rows',
            idea='Add mat[i][i] and mat[i][n−1−i] for each row; the centre cell of an odd matrix is counted once.',
            approach=r"""
**Both diagonals per row.** Row `i` contributes `mat[i][i]` and `mat[i][n-1-i]`; when those are the same cell (`i == n-1-i`), add it once.

* Time: **O(n)** — two cells per row.
* Space: **O(1)**.
""",
            code=r"""
class MatrixDiagonalSum {
public:
    int diagonalSum(const std::vector<std::vector<int>>& mat) {
        int n = std::ssize(mat), sum = 0;
        for (int i = 0; i < n; ++i) {
            sum += mat[i][i];
            if (i != n - 1 - i) sum += mat[i][n - 1 - i];
        }
        return sum;
    }
};
""",
            trace=r"""
function run(m) {
  const n = m.length, hl = {}; let sum = 0;
  A.step('Each row has one cell on each diagonal.', A.grid('matrix', m));
  for (let i = 0; i < n; i++) {
    const j = n - 1 - i; sum += m[i][i]; hl[`${i},${i}`] = 'ok';
    if (i !== j) { sum += m[i][j]; hl[`${i},${j}`] = 'alt'; }
    A.step(i === j ? `Row ${i}: the centre ${m[i][i]} is on both diagonals; count it once.` : `Row ${i}: add ${m[i][i]} and ${m[i][j]}.`, A.grid('matrix', m, { hl }), A.vars({ sum }));
  }
  A.step(`Diagonal sum: ${sum}.`, A.text('Result', sum, 'ok'));
}
A.scenario('Odd size', '3 × 3', () => run([[1, 2, 3], [4, 5, 6], [7, 8, 9]]));
""",
        ),
    ],
)
