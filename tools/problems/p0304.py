"""304. Range Sum Query 2D - Immutable"""

PROBLEM = dict(
    num=304,
    slug='range-sum-query-2d-immutable',
    title='Range Sum Query 2D - Immutable',
    diff='Medium',
    topic='Prefix Sum',
    spec=r"""
Implement `NumMatrix`:

* `NumMatrix(vector<vector<int>> matrix)`
* `int sumRegion(int row1, int col1, int row2, int col2)` — the sum of the rectangle with corners `(row1, col1)` and `(row2, col2)`,
  inclusive, in O(1).

**Example**
```
matrix = [[3,0,1,4,2],[5,6,3,2,1],[1,2,0,1,5],[4,1,0,1,7],[1,0,3,0,5]]
sumRegion(2,1,4,3) → 8, sumRegion(1,1,2,2) → 11, sumRegion(1,2,2,4) → 12
```

**Constraints**
* `1 <= m, n <= 200`, up to `10^4` queries
""",
    test=r"""
TEST(example) {
    NumMatrix m({{3, 0, 1, 4, 2}, {5, 6, 3, 2, 1}, {1, 2, 0, 1, 5}, {4, 1, 0, 1, 7}, {1, 0, 3, 0, 5}});
    expectEqual(8, m.sumRegion(2, 1, 4, 3));
    expectEqual(11, m.sumRegion(1, 1, 2, 2));
    expectEqual(12, m.sumRegion(1, 2, 2, 4));
    expectEqual(3, m.sumRegion(0, 0, 0, 0));
    expectEqual(58, m.sumRegion(0, 0, 4, 4));
}
""",
    versions=[
        dict(
            name='Add the cells directly',
            idea='Go through the whole region for each question.',
            approach=r"""
**No preparation.** Good if there are only a few questions about small regions.

* Time: **O(m · n)** — for `sumRegion` in the worst case.
* Space: **O(1)** — only a reference to the matrix.
""",
            code=r"""
class NumMatrix {
    std::vector<std::vector<int>> matrix;

public:
    explicit NumMatrix(const std::vector<std::vector<int>>& matrix) : matrix(matrix) {}

    int sumRegion(int row1, int col1, int row2, int col2) {
        int sum = 0;
        for (int r = row1; r <= row2; ++r)
            for (int c = col1; c <= col2; ++c) sum += matrix[r][c];
        return sum;
    }
};
""",
            tc='n2',
            sc='1',
            trace=r"""
function run(M, [a, b, c, d]) {
  let s = 0; const D = {}; A.step(`Rows ${a} to ${c}, columns ${b} to ${d}.`, A.grid('matrix', M)); for (let r = a; r <= c; r++) for (let k = b; k <= d; k++) { s += M[r][k]; A.step(`Add ${M[r][k]}: ${s}.`, A.grid('matrix', M, { hl: { ...D, [`${r},${k}`]: 'cur' } }), A.vars({ sum: s })); D[`${r},${k}`] = 'ok'; } A.step(`${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Nine cells', 'sumRegion(2, 1, 4, 3)', () => run([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]], [2, 1, 4, 3]));
""",
        ),
        dict(
            name='Prefix sums per row',
            idea='Every row of the region is a difference of two values.',
            approach=r"""
**One dimension prepared.** `sums[r][c]` is the sum of the first `c` numbers in row `r`. A region with `h` rows needs `h` subtractions.

* Time: **O(m)** — for `sumRegion`; the preparation takes O(m · n).
* Space: **O(m · n)** — the sums.
""",
            code=r"""
class NumMatrix {
    std::vector<std::vector<int>> sums;

public:
    explicit NumMatrix(const std::vector<std::vector<int>>& matrix) {
        sums = std::vector<std::vector<int>>(matrix.size(), std::vector<int>(matrix[0].size() + 1));
        for (int r = 0; r < std::ssize(matrix); ++r)
            for (int c = 0; c < std::ssize(matrix[0]); ++c) sums[r][c + 1] = sums[r][c] + matrix[r][c];
    }

    int sumRegion(int row1, int col1, int row2, int col2) {
        int sum = 0;
        for (int r = row1; r <= row2; ++r) sum += sums[r][col2 + 1] - sums[r][col1];
        return sum;
    }
};
""",
            tc='n',
            sc='n2',
            trace=r"""
function run(M, [a, b, c, d]) {
  const S = M.map(r => { const s = [0]; r.forEach((x, i) => s.push(s[i] + x)); return s; }), H = {}; for (let r = a; r <= c; r++) for (let k = b; k <= d; k++) H[`${r},${k}`] = 'sel'; A.step('The region of the question.', A.grid('matrix', M, { hl: H })); S.forEach((s, r) => A.step(`Running sums of row ${r}.`, A.grid('matrix', M, { hl: Object.fromEntries(M[r].map((_, k) => [`${r},${k}`, 'cur'])) }), A.grid('sums', S.map((x, i) => (i <= r ? x : x.map(() => '')))))); let t = 0; for (let r = a; r <= c; r++) { const v = S[r][d + 1] - S[r][b]; t += v; A.step(`Row ${r}: ${S[r][d + 1]} - ${S[r][b]} = ${v}.`, A.grid('sums', S, { hl: { [`${r},${d + 1}`]: 'ok', [`${r},${b}`]: 'bad' } }), A.vars({ sum: t })); } A.step(`${t}.`, A.text('Result', t, 'ok'));
}
A.scenario('Three rows', 'sumRegion(2, 1, 4, 3)', () => run([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]], [2, 1, 4, 3]));
""",
        ),
        dict(
            name='2-D prefix sums',
            idea='2-D prefix sums: a rectangle is one big prefix minus two strips plus the corner counted twice.',
            approach=r"""
**Inclusion–exclusion.** `P[r][c]` is the sum of the top-left `r × c` block, built as
`P[r][c] = M[r-1][c-1] + P[r-1][c] + P[r][c-1] - P[r-1][c-1]`. A query is
`P[r2+1][c2+1] - P[r1][c2+1] - P[r2+1][c1] + P[r1][c1]`.

* Time: **O(1)** — per query, after O(mn) setup.
* Space: **O(mn)** — the prefix table.
""",
            code=r"""
class NumMatrix {
    std::vector<std::vector<int>> prefix;

public:
    explicit NumMatrix(const std::vector<std::vector<int>>& matrix) {
        int m = std::ssize(matrix), n = std::ssize(matrix[0]);
        prefix = std::vector<std::vector<int>>(m + 1, std::vector<int>(n + 1));
        for (int r = 1; r <= m; ++r)
            for (int c = 1; c <= n; ++c)
                prefix[r][c] = matrix[r - 1][c - 1] + prefix[r - 1][c] + prefix[r][c - 1] - prefix[r - 1][c - 1];
    }

    int sumRegion(int row1, int col1, int row2, int col2) {
        return prefix[row2 + 1][col2 + 1] - prefix[row1][col2 + 1] - prefix[row2 + 1][col1] + prefix[row1][col1];
    }
};
""",
            trace=r"""
function run(M, q) {
  const m = M.length, n = M[0].length, P = Array.from({ length: m + 1 }, () => new Array(n + 1).fill(0));
  for (let r = 1; r <= m; r++) for (let c = 1; c <= n; c++) P[r][c] = M[r - 1][c - 1] + P[r - 1][c] + P[r][c - 1] - P[r - 1][c - 1];
  A.step('P[r][c] holds the sum of the top-left r × c block (with an extra zero row and column).', A.grid('matrix', M), A.grid('prefix P', P));
  const [r1, c1, r2, c2] = q, hl = {};
  for (let r = r1; r <= r2; r++) for (let c = c1; c <= c2; c++) hl[`${r},${c}`] = 'cur';
  A.step(`Query rows ${r1}–${r2}, columns ${c1}–${c2}.`, A.grid('matrix', M, { hl }));
  A.step(`Start from P[${r2 + 1}][${c2 + 1}] = ${P[r2 + 1][c2 + 1]}; subtract the strip above, P[${r1}][${c2 + 1}] = ${P[r1][c2 + 1]}, and the strip to the left, P[${r2 + 1}][${c1}] = ${P[r2 + 1][c1]}.`, A.grid('prefix P', P, { hl: { [`${r2 + 1},${c2 + 1}`]: 'ok', [`${r1},${c2 + 1}`]: 'bad', [`${r2 + 1},${c1}`]: 'bad', [`${r1},${c1}`]: 'alt' } }));
  const s = P[r2 + 1][c2 + 1] - P[r1][c2 + 1] - P[r2 + 1][c1] + P[r1][c1];
  A.step(`The top-left corner P[${r1}][${c1}] = ${P[r1][c1]} was subtracted twice; add it back. Sum = ${s}.`, A.text('Result', s, 'ok'));
}
A.scenario('Example', 'sumRegion(2,1,4,3)', () => run([[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]], [2, 1, 4, 3]));
""",
        ),
    ],
)
